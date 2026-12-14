
def merge_followup_requirements(
    old_requirements,
    followup_requirements,
    keep_previous
):

    updated_requirements = []

    if keep_previous:
        updated_requirements.extend(old_requirements)

    for requirement in followup_requirements:

        if requirement not in updated_requirements:
            updated_requirements.append(requirement)

    return updated_requirements


def track_changes(old_requirements, new_requirements):

    added = []
    removed = []
    unchanged = []

    for requirement in new_requirements:

        if requirement not in old_requirements:
            added.append(requirement)
        else:
            unchanged.append(requirement)

    for requirement in old_requirements:

        if requirement not in new_requirements:
            removed.append(requirement)

    return {
        "added": added,
        "removed": removed,
        "unchanged": unchanged
    }