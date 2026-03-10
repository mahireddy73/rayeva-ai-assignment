def calculate_impact(quantity, plastic_per_item):

    total_plastic = quantity * plastic_per_item

    result = {
        "quantity": quantity,
        "plastic_per_item": plastic_per_item,
        "total_plastic_saved": total_plastic
    }

    return result