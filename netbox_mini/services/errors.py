MESSAGES = {
    1062: "That value already exists",
    1451: "Cannot change or delete: other records still use it",
    1452: "A referenced record does not exist or does not match",
    3819: "A value breaks a database rule",
}


def explain(error):
    code = error.args[0]
    if code == 1644:  
        return error.args[1]
    return MESSAGES.get(code, f"Database error: {error}")
