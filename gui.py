import tkinter
from tkinter import ttk
from tkinter import filedialog
from images import convert, Status

def bootstrap(source_path, extension):
    msg = convert(source_path=source_path, extension=extension)
    if msg is Status.SUCCESS:
        return "Success"
    elif msg is Status.DUPLICATE_FILE:
        return "File with same name already exist in output directory"
    elif msg is Status.INVALID_FORMAT:
        return "The input image format is not supported"
    elif msg is Status.NOT_FOUND:
        return "File not found"
    else:
        return "An error occurred"

class gui(ttk.Frame):
    output_option = ["PNG", "JPEG"]
    output_select = ""
    img_path = ""

    def __init__(self, parent: tkinter.Tk) ->None:
        super().__init__(parent, padding=16)
        self.pack(fill="both", expand=True)

        self.nameVar = tkinter.StringVar()
        self.label = tkinter.Label(self, text="ImageConvert")

        self._build_window()
        self._layout_window()

    def pick_file(self):
        self.img_path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
        )
        if not self.img_path:
            return
        self.display_file_name.config(text=self.img_path)

    def _build_window(self):
        self.status_label = tkinter.Label(self, text="Select an Image")
        self.open_button = tkinter.Button(self, text="Open", command=self.pick_file)
        self.display_file_name = tkinter.Label(self, text="No file")
        self.comb = ttk.Combobox(self, values=self.output_option, state="readonly")
        self.comb.set("Convert to")
        self.comb.pack(pady=4)
        self.start_button = tkinter.Button(self, text="Convert", command=self.run)
        self.output_msg = tkinter.Label(self, text="")

    def _layout_window(self):
        self.status_label.pack()
        self.open_button.pack()
        self.display_file_name.pack()
        self.start_button.pack()
        self.output_msg.pack()

    def run(self):
        self.output_select = self.comb.get()
        return_msg = bootstrap(self.img_path, self.output_select)
        self.output_msg.config(text=return_msg)

def start_gui() -> None:
    root = tkinter.Tk()
    root.title("ImageConvert")
    root.geometry("800x600")
    gui(root)
    root.mainloop()