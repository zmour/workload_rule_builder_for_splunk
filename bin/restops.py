"""Shared runner for the app's write commands: plan REST calls per row, apply them only when dryrun=false."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from splunklib.searchcommands import dispatch, StreamingCommand, Configuration, Option, validators  # noqa: E402


def make_command(ops):
    @Configuration(distributed=False)
    class ApplyCommand(StreamingCommand):
        """Each row is turned into REST calls by ops[op](service, row). Nothing is written while dryrun=true."""
        op = Option(require=True, validate=validators.Set(*sorted(ops)))
        dryrun = Option(require=False, default=True, validate=validators.Boolean())

        def stream(self, records):
            plan = ops[self.op]
            for r in records:
                try:
                    calls = plan(self.service, r) or []
                    for method, path, body, _ in calls:
                        if self.dryrun:
                            continue
                        if method == "POST":
                            self.service.post(path, **body)
                        elif method == "DELETE":
                            self.service.delete(path)
                        else:
                            raise ValueError("unsupported method " + method)
                    r["result"] = ("dry run" if self.dryrun else "applied") if calls else "ok"
                    r["detail"] = "; ".join(c[3] for c in calls if c[3]) or "nothing to change"
                except Exception as e:  # report per row, keep processing the others
                    r["result"] = "error"
                    r["detail"] = str(e)[:300]
                yield r
    return ApplyCommand
