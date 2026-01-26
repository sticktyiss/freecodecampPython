def add_setting(settings, pair):
    pair_key = pair[0].lower()
    pair_val = pair[1].lower()

    if pair_key in settings:
        return f"Setting '{pair_key}' already exists! Cannot add a new setting with this name."
    else:
        settings[pair_key] = pair_val
        return f"Setting '{pair_key}' added with value '{pair_val}' successfully!"

def update_setting(settings, pair):
    pair_key = pair[0].lower()
    pair_val = pair[1].lower()

    if pair_key in settings:
        settings[pair_key] = pair_val
        return f"Setting '{pair_key}' updated to '{pair_val}' successfully!"
    else:
        return f"Setting '{pair_key}' does not exist! Cannot update a non-existing setting."
    
def delete_setting(settings, pair):
    pair_key = pair.lower()

    if pair_key in settings:
        settings.pop(pair_key)
        return f"Setting '{pair_key}' deleted successfully!"
    else:
        return f"Setting not found!"

def view_settings(settings):
    if settings == {}:
        return f"No settings available."
    else:
        listed_settings = ''
        for pair in settings.items():
            listed_settings += f'{pair[0].capitalize()}: {pair[1]}\n'
        return f"Current User Settings:\n{listed_settings}"

test_settings = {'chicken':'JoCKey','ham':'sandwhich'}

print(view_settings(test_settings))