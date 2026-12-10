
import numpy as np
import tkinter as tk
from tkinter import messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from plot_navigation import PlotNavigation


class FunctionPlotter:

    def __init__(self, parser):

        self.parser = parser

        self.plotted_functions = []
        self.lines = []

        self.initial_xlim = (-10, 10)
        self.initial_ylim = (-10, 10)

        self.navigation = None

    def open_window(self):

        self.plot_window = tk.Toplevel()

        self.plot_window.title("Function Plotter")
        self.plot_window.geometry("900x700")

        self.plot_window.rowconfigure(3, weight=1)
        self.plot_window.columnconfigure(0, weight=1)

        self.entry = tk.Entry(
            self.plot_window,
            font=("Arial", 14),
            width=30
        )

        self.entry.grid(
            row=0,
            column=0,
            pady=10
        )

        self.entry.bind(
            "<KeyRelease>",
            self.check_input
        )

        buttons_frame = tk.Frame(self.plot_window)

        buttons_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10,
            pady=5
        )

        self.draw_button = tk.Button(
            buttons_frame,
            text="Draw",
            font=("Arial", 12, "bold"),
            command=self.draw_function,
            state=tk.DISABLED
        )

        self.draw_button.pack(side=tk.LEFT)

        self.clear_button = tk.Button(
            buttons_frame,
            text="Reset",
            font=("Arial", 12, "bold"),
            command=self.clear_plot,
            state=tk.DISABLED
        )

        self.clear_button.pack(side=tk.RIGHT)

        self.figure = Figure(
            figsize=(6, 4),
            dpi=100
        )

        self.axes = self.figure.add_subplot(111)

        self.configure_axes()

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=self.plot_window
        )

        self.navigation = PlotNavigation(
            self.axes,
            self.canvas,
            self.initial_xlim,
            self.initial_ylim
        )

        controls_frame = tk.Frame(self.plot_window)

        controls_frame.grid(
            row=2,
            column=0,
            pady=5
        )

        self.zoom_in_button = tk.Button(
            controls_frame,
            text="Zoom In (+)",
            command=self.navigation.zoom_in
        )

        self.zoom_in_button.pack(
            side=tk.LEFT,
            padx=5
        )

        self.zoom_out_button = tk.Button(
            controls_frame,
            text="Zoom Out (-)",
            command=self.navigation.zoom_out
        )

        self.zoom_out_button.pack(
            side=tk.LEFT,
            padx=5
        )

        self.reset_view_button = tk.Button(
            controls_frame,
            text="Reset View",
            command=self.navigation.reset_view
        )

        self.reset_view_button.pack(
            side=tk.LEFT,
            padx=5
        )

        self.canvas.mpl_connect(
            "pick_event",
            self.on_legend_click
        )

        self.canvas.mpl_connect(
            "button_press_event",
            self.navigation.start_pan
        )

        self.canvas.mpl_connect(
            "motion_notify_event",
            self.navigation.pan
        )

        self.canvas.mpl_connect(
            "button_release_event",
            self.navigation.stop_pan
        )

        self.canvas.get_tk_widget().grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=10,
            pady=5
        )

        self.canvas.draw()

    def configure_axes(self):

        self.axes.set(
            xlim=self.initial_xlim,
            ylim=self.initial_ylim,
            xlabel="X",
            ylabel="Y",
            title="Function Plotter"
        )

        self.axes.axhline(
            0,
            color="black",
            linewidth=1
        )

        self.axes.axvline(
            0,
            color="black",
            linewidth=1
        )

        self.axes.grid(
            True,
            linestyle="--",
            linewidth=0.5,
            alpha=0.7
        )

    def on_legend_click(self, event):

        legend_text = event.artist

        original_line = legend_text.original_line

        visible = not original_line.get_visible()

        original_line.set_visible(visible)

        legend_text.set_alpha(
            1.0 if visible else 0.2
        )

        self.canvas.draw_idle()

    def check_input(self, event=None):

        state = (
            tk.NORMAL
            if self.entry.get().strip()
            else tk.DISABLED
        )

        self.draw_button.config(state=state)
        self.clear_button.config(state=state)

    def draw_function(self):

        try:

            self.plot_function(
                self.entry.get()
            )

        except (ValueError, TypeError, OverflowError) as error:

            messagebox.showerror(
                "Plot Error",
                str(error)
            )

    def clear_plot(self):

        self.entry.delete(0, tk.END)

        self.axes.clear()

        self.plotted_functions.clear()
        self.lines.clear()

        self.navigation.reset_pan_state()

        self.configure_axes()

        self.canvas.draw()

        self.check_input()

    def plot_function(self, expression):

        if expression in self.plotted_functions:
            return

        x_values = np.linspace(-10, 10, 400)

        y_values = []

        original_angle_mode = self.parser.angle_mode

        try:

            self.parser.angle_mode = "RAD"

            for x in x_values:

                try:

                    y = self.parser.parse(
                        expression,
                        x=x
                    )

                    y_values.append(y)

                except (ValueError, TypeError, OverflowError):

                    y_values.append(np.nan)

        finally:

            self.parser.angle_mode = original_angle_mode

        line, = self.axes.plot(
            x_values,
            y_values,
            label=f"y = {expression}"
        )

        self.lines.append(line)

        self.plotted_functions.append(expression)

        legend = self.axes.legend()

        for legend_text, original_line in zip(
            legend.get_texts(),
            self.lines
        ):

            legend_text.set_picker(True)
            legend_text.original_line = original_line

        self.canvas.draw()
