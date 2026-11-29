# Q1 (v2): "החתן הוא נכד של סבתא רחל, אמא של אבא שלי, ולאבא שלי אין אחים ואין אחיות." מה החתן למאיה?
# candidates: role -> (grandmother via which parent line, parent of the candidate)
roles = {
    "אחיה של מאיה": "אבא",            # son of dad
    "בן דודה מצד אבא": "אח/אחות של אבא",
    "בן דודה מצד אמא": "אח/אחות של אמא",
    "דודה (אח של אבא)": None,          # a son of Rachel, not a grandson
    "אביה של מאיה": None,              # a son of Rachel, not a grandson
    "אחיינה (בן של אח/אחות)": "נין",   # great-grandson
}
children_of_rachel = {"אבא"}  # dad has no brothers or sisters
sol = [r for r, parent in roles.items() if parent in children_of_rachel]
print("Q1 solutions:", sol)
assert sol == ["אחיה של מאיה"]
