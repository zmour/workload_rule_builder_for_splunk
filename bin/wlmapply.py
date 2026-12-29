VALID = {"alert", "move", "abort"}


def create(service, row):
    name, pred, action = row.get("name"), row.get("predicate"), row.get("action")
    if not name or not pred or action not in VALID:
        raise ValueError("name, predicate and a valid action are required")
    body = {"name": name, "predicate": pred, "action": action}
    if action == "move":
        if not row.get("workload_pool"):
            raise ValueError("move needs a target pool")
        body["workload_pool"] = row["workload_pool"]
    if row.get("user_message"):
        body["user_message"] = row["user_message"][:200]
    return [("POST", "/services/workloads/rules", body, f"create rule {name}: {pred} -> {action}")]


OPS = {"create": create}


if __name__ == "__main__":
    from restops import make_command, dispatch
    import sys
    dispatch(make_command(OPS), sys.argv, sys.stdin, sys.stdout, __name__)
