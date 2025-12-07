import json

def get_grid_component():
    options = []
    with open("components.json", "r") as file:
        data = json.load(file)
        for component in data["one-use"]:
            options.append(component)
        for component in data["multi-use"]:
            for i in range(component[1]):
                options.append(component[0])
    return options

if __name__ == '__main__':
    print(get_grid_component())