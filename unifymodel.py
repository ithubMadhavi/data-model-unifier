# unify_models.py

def unify_data_models(model_a, model_b, field_map):
    unified = {}

    # Use field map to merge values
    for key_a, key_b in field_map.items():
        unified[key_a] = model_a.get(key_a) or model_b.get(key_b)

    # Add remaining fields from model A
    for key in model_a:
        if key not in field_map:
            unified[key] = model_a[key]

    # Add remaining fields from model B
    for key in model_b:
        if key not in field_map.values():
            unified[key] = model_b[key]

    return unified


# Example data models
model_a = {
    "first_name": "Alice",
    "last_name": "Smith",
    "email": "ALICE@example.com"
}

model_b = {
    "fname": "Alice",
    "lname": "Smith",
    "email_address": "alice@example.com",
    "phone": "123-456-7890"
}

# Manual field mapping: model_a_field -> model_b_field
field_map = {
    "first_name": "fname",
    "last_name": "lname",
    "email": "email_address"
}

# Run the unification
unified_model = unify_data_models(model_a, model_b, field_map)

# Print result
print("Unified Model:")
print(unified_model)
