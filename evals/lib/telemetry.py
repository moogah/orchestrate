"""Claude Code's OpenTelemetry for a trial: a local OTLP receiver per run, the variables that point a session at
it, and what a trial's exports say (skill-evals § Working time leaves out the waits on the user, § A result's
cost is split by agent).

Probes: research/skill-cost/probes/ (otel-on-trials, spawn-minimal). The per-request `cost_usd` sums to the
session's `total_cost_usd`; a spawned agent's requests carry its `agent_id`; `claude_code.tool.blocked_on_user`
spans measure each wait on the host (Claude Code's `active_time.total` counts the waits, so it is not used).
The exporter is OTLP http/json: `console` would write to stdout, which is the session's stream.
"""
import json, os, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TAG = "evals.trial"          # names the run and the trial's number, never the case: a step can read its environment


class Receiver:
    """Appends each export, with the time it arrived, to one JSONL file for the run."""

    def __init__(self, path):
        self.path, self.lock, self.last = path, threading.Lock(), {}
        rec = self

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                raw = self.rfile.read(int(self.headers.get("content-length", 0)))
                try: body = json.loads(raw)
                except Exception: body = {}
                now = time.time()
                with rec.lock, open(rec.path, "a") as f:
                    f.write(json.dumps({"t": now, "path": self.path, "body": body}) + "\n")
                    for tag in _tags(body):
                        rec.last[tag] = now
                self.send_response(200); self.send_header("content-type", "application/json"); self.end_headers()
                self.wfile.write(b"{}")

            def log_message(self, *a): pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.port = self.server.server_address[1]
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def env(self, tag):
        """The variables a trial's session is launched with (passed through `env`: the harness strips every CLAUDE*
        variable it inherits)."""
        return {"CLAUDE_CODE_ENABLE_TELEMETRY": "1", "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA": "1",
                "OTEL_METRICS_EXPORTER": "otlp", "OTEL_LOGS_EXPORTER": "otlp", "OTEL_TRACES_EXPORTER": "otlp",
                "OTEL_EXPORTER_OTLP_PROTOCOL": "http/json",
                "OTEL_EXPORTER_OTLP_ENDPOINT": f"http://127.0.0.1:{self.port}",
                "OTEL_METRIC_EXPORT_INTERVAL": "1000", "OTEL_LOGS_EXPORT_INTERVAL": "1000",
                "OTEL_TRACES_EXPORT_INTERVAL": "1000", "OTEL_RESOURCE_ATTRIBUTES": f"{TAG}={tag}"}

    def settle(self, tag, quiet=1.5, limit=10.0):
        """Wait, after the session has ended, until no export for the trial has arrived for `quiet` seconds."""
        t0 = time.time()
        while time.time() - t0 < limit:
            if time.time() - self.last.get(tag, 0) >= quiet and tag in self.last:
                return
            time.sleep(0.25)

    def close(self):
        self.server.shutdown()


def _av(v):
    for k in ("stringValue", "intValue", "doubleValue", "boolValue"):
        if k in v:
            return v[k]
    return None


def _attrs(a):
    return {x["key"]: _av(x.get("value", {})) for x in a or []}


def _tags(body):
    for key in ("resourceLogs", "resourceSpans", "resourceMetrics"):
        for r in body.get(key, []):
            t = _attrs(r.get("resource", {}).get("attributes")).get(TAG)
            if t:
                yield t


def read(path, tag):
    """The trial's events (log records) and spans, from the run's file."""
    events, spans = [], []
    if not os.path.exists(path):
        return events, spans
    for line in open(path):
        try: b = json.loads(line)["body"]
        except Exception: continue
        for rl in b.get("resourceLogs", []):
            if _attrs(rl.get("resource", {}).get("attributes")).get(TAG) != tag:
                continue
            for sl in rl.get("scopeLogs", []):
                for lr in sl.get("logRecords", []):
                    a = _attrs(lr.get("attributes"))
                    a.setdefault("event.name", _av(lr.get("body", {})) or "")
                    a["event.name"] = str(a["event.name"]).removeprefix("claude_code.")
                    events.append(a)
        for rs in b.get("resourceSpans", []):
            if _attrs(rs.get("resource", {}).get("attributes")).get(TAG) != tag:
                continue
            for ss in rs.get("scopeSpans", []):
                for sp in ss.get("spans", []):
                    spans.append({"name": sp["name"], "attrs": _attrs(sp.get("attributes")),
                                  "seconds": (int(sp["endTimeUnixNano"]) - int(sp["startTimeUnixNano"])) / 1e9})
    return events, spans


TOKENS = ("input_tokens", "output_tokens", "cache_read_tokens", "cache_creation_tokens")


def summarize(path, tag, spawns):
    """What the trial's telemetry says: the seconds it waited on its host, and its cost split by agent. `spawns`
    are the main thread's Agent calls in order ({description, subagent_type}); a spawned agent is named by the call
    that started it, joined by order of first request (the metric names agents only by type)."""
    events, spans = read(path, tag)
    reqs = [e for e in events if e["event.name"] == "api_request"]
    if not reqs:
        return None
    parts, order = {}, []
    for e in reqs:
        aid = e.get("agent_id") or "main"
        if aid not in parts:
            parts[aid] = {"agent_id": None if aid == "main" else aid, "requests": 0, "cost_usd": 0.0,
                          **{k: 0 for k in TOKENS}}
            if aid != "main":
                order.append(aid)
        p = parts[aid]
        p["requests"] += 1
        p["cost_usd"] += float(e.get("cost_usd") or 0)
        for k in TOKENS:
            p[k] += int(e.get(k) or 0)
    agents = []
    for i, aid in enumerate(order):
        p = parts[aid]
        src = next((e.get("query_source") for e in reqs if e.get("agent_id") == aid), None)
        agents.append({**p, "cost_usd": round(p["cost_usd"], 6), "type": src,
                       "spawn": spawns[i] if i < len(spawns) else None})
    main = parts.get("main", {"requests": 0, "cost_usd": 0.0, **{k: 0 for k in TOKENS}})
    main = {k: v for k, v in main.items() if k != "agent_id"}
    main["cost_usd"] = round(main["cost_usd"], 6)
    blocked = [s for s in spans if s["name"] == "claude_code.tool.blocked_on_user"]
    return {"blocked_s": round(sum(s["seconds"] for s in blocked), 2),
            "waits": [round(s["seconds"], 2) for s in blocked if s["seconds"] >= 0.05],
            "cost_usd": round(sum(float(e.get("cost_usd") or 0) for e in reqs), 6),
            "main": main, "agents": agents, "join": "order of first request" if agents else None}
