import customtkinter as ctk
from PIL import Image

from calc import Calculation


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("600x600")
        self.title("Xmas tree clac")

        self.input_frame = CTKFrame(self)
        self.input_frame.grid(row=0, column=0)


class CTKFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.tp_image_path = "assets/td_template_specs.jpg"

        # Input fields
        self.gamma_entry = ctk.CTkEntry(self, placeholder_text="Gamma")
        self.gamma_entry.grid(row=0, column=0, padx=10)

        self.beta_entry = ctk.CTkEntry(self, placeholder_text="Beta")
        self.beta_entry.grid(row=1, column=0, padx=10)

        self.height_entry = ctk.CTkEntry(self, placeholder_text="Height")
        self.height_entry.grid(row=2, column=0, padx=10)

        self.width_entry = ctk.CTkEntry(self, placeholder_text="Width")
        self.width_entry.grid(row=3, column=0, padx=10)

        self.step_amount_entry = ctk.CTkEntry(self, placeholder_text="Step amount")
        self.step_amount_entry.grid(row=4, column=0, padx=10)

        self.overlap_entry = ctk.CTkEntry(self, placeholder_text="Overlap per step")
        self.overlap_entry.grid(row=5, column=0, padx=10)

        self.thickness_entry = ctk.CTkEntry(self, placeholder_text="Thickness of material")
        self.thickness_entry.grid(row=6, column=0, padx=10)

        self.percent_entry = ctk.CTkEntry(self, placeholder_text="Bigger top step")
        self.percent_entry.grid(row=7, column=0, padx=10)

        self.generate_button = ctk.CTkButton(self, text="Generate", command=self.get_input)
        self.generate_button.grid(row=8, column=0)

        # Check if entry field gets a keyrelease event
        self.entry_fields = (
            self.gamma_entry,
            self.beta_entry,
            self.height_entry,
            self.width_entry,
            self.step_amount_entry,
            self.overlap_entry,
            self.thickness_entry,
            self.percent_entry
        )
        for entry_field in self.entry_fields:
            entry_field.bind("<KeyRelease>", self.entry_field_input)

        # Labels for calculation results
        self.longer_top_step_label = ctk.CTkLabel(self, text="Longer Top Step", fg_color="transparent", corner_radius=8, border_width=2)
        self.longer_top_step_label.grid(row=0, column=2, padx=10, pady=10)

        self.other_steps_label = ctk.CTkLabel(self, text="Other Steps", fg_color="transparent", corner_radius=8, border_width=2)
        self.other_steps_label.grid(row=1, column=2, padx=10, pady=10)

        self.top_step_a_label = ctk.CTkLabel(self, text="Top Step A", fg_color="transparent", corner_radius=8, border_width=2)
        self.top_step_a_label.grid(row=0, column=2, padx=10, pady=10)

        self.top_step_b_label = ctk.CTkLabel(self, text="Top Step B", fg_color="transparent", corner_radius=8, border_width=2)
        self.top_step_b_label.grid(row=1, column=2, padx=10, pady=10)

        self.bottom_steps_label = ctk.CTkLabel(self, text="Bottom Steps", fg_color="transparent", corner_radius=8, border_width=2)
        self.bottom_steps_label.grid(row=2, column=2, padx=10, pady=10)


        # Template pictures
        self.tp_image = ctk.CTkImage(Image.open("assets/td_template_specs.jpg"), size=(821 / 2.5, 1094 / 2.5))
        self.tp_label = ctk.CTkLabel(self, text="", image=self.tp_image)
        self.tp_label.grid(row=0, column=1, padx=10, pady=10, rowspan=8)

        self.td_image_button = ctk.CTkButton(self, text="Drawn / Real tree", command=self.change_tp_image)
        self.td_image_button.grid(row=8, column=1)

    def labels_without_percent(self):
        self.longer_top_step_label.grid()
        self.other_steps_label.grid()

        self.top_step_a_label.grid_remove()
        self.top_step_b_label.grid_remove()
        self.bottom_steps_label.grid_remove()

    def labels_with_percent(self):
        self.longer_top_step_label.grid_remove()
        self.other_steps_label.grid_remove()

        self.top_step_a_label.grid()
        self.top_step_b_label.grid()
        self.bottom_steps_label.grid()

    def change_tp_image(self):
        if self.tp_image_path == "assets/real_tree_template.jpg":
            self.tp_image_path = "assets/td_template_specs.jpg"
        else:
            self.tp_image_path = "assets/real_tree_template.jpg"
        self.new_td_image = ctk.CTkImage(Image.open(self.tp_image_path), size=(821 / 2.5, 1094 / 2.5))
        self.tp_label.configure(image=self.new_td_image)

    def get_input(self):
        self.gamma = self.gamma_entry.get()
        self.beta = self.beta_entry.get()
        self.height = self.height_entry.get()
        self.width = self.width_entry.get()
        self.step_amount = self.step_amount_entry.get()
        self.overlap = self.overlap_entry.get()
        self.thickness = self.thickness_entry.get()
        self.percent = self.percent_entry.get()

    def entry_field_input(self, event):
        self.get_input()
        entrys = {
            "gamma": self.gamma,
            "beta": self.beta,
            "height": self.height,
            "width": self.width
        }

        entry_fields = {self.height_entry, self.width_entry, self.gamma_entry, self.beta_entry}

        allowed_combinations = {
            frozenset({"height"}): {self.height_entry},
            frozenset({"height", "gamma"}): {self.height_entry, self.gamma_entry},
            frozenset({"height", "width"}): {self.height_entry, self.width_entry},
            frozenset({"width"}): {self.width_entry},
            frozenset({"width", "beta"}): {self.width_entry, self.beta_entry}
        }
        combi = set()
        for entry, value in entrys.items():
            if value:
                for allowed_combi_str, allowed_combi_entry in allowed_combinations.items():
                    if entry in allowed_combi_str:
                        for i in allowed_combi_entry:
                            combi.add(i)
        not_allowed = combi ^ entry_fields
        for j in not_allowed:
            j.configure(state="disabled")
        for k in combi:
            k.configure(state="normal")
        if not combi:
            for l in entry_fields:
                l.configure(state="normal")
