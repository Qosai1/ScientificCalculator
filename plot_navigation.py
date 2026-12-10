
class PlotNavigation:

    def __init__(self, axes, canvas, initial_xlim, initial_ylim):

        self.axes = axes
        self.canvas = canvas

        self.initial_xlim = initial_xlim
        self.initial_ylim = initial_ylim

        self.min_range = 3
        self.max_range = 40
        self.zoom_factor = 1.5

        self.pan_start = None
        self.pan_limit = 15

    def zoom_in(self):

        x_min, x_max = self.axes.get_xlim()
        y_min, y_max = self.axes.get_ylim()

        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2

        x_range = (x_max - x_min) / self.zoom_factor
        y_range = (y_max - y_min) / self.zoom_factor

        if x_range < self.min_range or y_range < self.min_range:
            return

        self.axes.set_xlim(
            x_center - x_range / 2,
            x_center + x_range / 2
        )

        self.axes.set_ylim(
            y_center - y_range / 2,
            y_center + y_range / 2
        )

        self.canvas.draw_idle()

    def zoom_out(self):

        x_min, x_max = self.axes.get_xlim()
        y_min, y_max = self.axes.get_ylim()

        x_center = (x_min + x_max) / 2
        y_center = (y_min + y_max) / 2

        x_range = (x_max - x_min) * self.zoom_factor
        y_range = (y_max - y_min) * self.zoom_factor

        if x_range > self.max_range or y_range > self.max_range:
            return

        self.axes.set_xlim(
            x_center - x_range / 2,
            x_center + x_range / 2
        )

        self.axes.set_ylim(
            y_center - y_range / 2,
            y_center + y_range / 2
        )

        self.canvas.draw_idle()

    def reset_view(self):

        self.axes.set_xlim(*self.initial_xlim)
        self.axes.set_ylim(*self.initial_ylim)

        self.canvas.draw_idle()

    def start_pan(self, event):

        if event.inaxes != self.axes:
            return

        if event.button != 1:
            return

        xlim = self.axes.get_xlim()
        ylim = self.axes.get_ylim()

        self.pan_start = (
            event.x,
            event.y,
            xlim,
            ylim
        )

    def pan(self, event):

        if self.pan_start is None:
            return

        start_x, start_y, original_xlim, original_ylim = self.pan_start

        bbox = self.axes.bbox

        if bbox.width == 0 or bbox.height == 0:
            return

        dx = -(
            (event.x - start_x)
            * (original_xlim[1] - original_xlim[0])
            / bbox.width
        )

        dy = -(
            (event.y - start_y)
            * (original_ylim[1] - original_ylim[0])
            / bbox.height
        )

        new_xlim = (
            original_xlim[0] + dx,
            original_xlim[1] + dx
        )

        new_ylim = (
            original_ylim[0] + dy,
            original_ylim[1] + dy
        )

        if (
            new_xlim[0] < -self.pan_limit
            or new_xlim[1] > self.pan_limit
            or new_ylim[0] < -self.pan_limit
            or new_ylim[1] > self.pan_limit
        ):
            return

        self.axes.set_xlim(*new_xlim)
        self.axes.set_ylim(*new_ylim)

        self.canvas.draw_idle()

    def stop_pan(self, event):

        self.pan_start = None

    def reset_pan_state(self):

        self.pan_start = None
