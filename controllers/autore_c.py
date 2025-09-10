from models import autore_action

def autore_controller():
    print("Sono nel controller")
    return autore_action.read_autori()
