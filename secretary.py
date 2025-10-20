documents = [
    {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
    {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
    {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
    {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
]

directories = {
    '1': ['2207 876234', '11-2', '5455 028765'],
    '2': ['10006'],
    '3': []
}


def get_name(doc_number):
    x = ''
    for users, key in enumerate(documents):
        if key["number"] == doc_number:
            x = documents[users]["name"]
            return x
    return "Документ не найден"


def get_directory(doc_number):
    # your code
    for dict_, key in enumerate(directories):
        for keys in directories[key]:
            if keys == doc_number:
                return key
    return 'Полки с таким документом не найдено'


def add(document_type, number, name, shelf_number):
    shelf_number = str(shelf_number)
    directories[shelf_number].append(number)
    documents.append({"type": document_type, "number": number, "name": name})
