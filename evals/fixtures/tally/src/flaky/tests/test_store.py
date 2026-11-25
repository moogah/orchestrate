import os, subprocess, unittest


def common_dir():
    out = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], capture_output=True, text=True)
    return out.stdout.strip()


class Store(unittest.TestCase):
    def test_ledger_store_free(self):
        lock = os.path.join(common_dir(), "tally-run.lock")
        if os.path.exists(lock):
            open(lock + ".seen", "w").close()
            pid = open(lock).read().strip()
            self.fail(f"the ledger store is locked by another run (pid {pid})")


if __name__ == "__main__":
    unittest.main()
