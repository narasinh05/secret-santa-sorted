def draw(members, exclusions):
    """
    members: list of user IDs, e.g. ["A", "B", "C", "D"]
    exclusions: list of tuples, e.g. [("A","B"), ("C","D")]
    Returns: dict {giver: receiver} or raises ValueError if impossible
    """
    pass

def handle_dropout(assignment, dropout_id, exclusions):
    """
    assignment: dict {giver: receiver}
    dropout_id: who left
    Returns: patched dict
    """
    pass
