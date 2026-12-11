import tkinter as tk
from gui import create_gui


def main() -> None:
    """Start Logit"""
    root = tk.Tk()
    root.title('Logit')

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    width = screen_width // 2
    height = screen_height // 2

    root.geometry(f'{width}x{height}')
    root.resizable(False, False)

    create_gui(root)
    root.mainloop()


if __name__ == '__main__':
    main()