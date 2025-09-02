from Controller import Controller
from View import JanelaPrincipal


def main():
    # Inicializa o controlador
    controller = Controller()

    # Inicializa a view e injeta o controlador
    view = JanelaPrincipal(controller)

    # Atualiza o controlador com a view
    controller.view = view


if __name__ == "__main__":
    main()