from bokeh.plotting import figure
from bokeh.embed import components

class FileDataGrapherBokeh:
    def __init__(self, analyzer=None):
        self.analyzer = analyzer

    def plot_vbars_for_dict(self, data_dict, title, x_label, y_label):
        keys = list(data_dict.keys())
        values = list(data_dict.values())

        p = figure(
            x_range=[str(k) for k in keys],
            title=title,
            toolbar_location=None,
            tools=""
        )
        p.vbar(x=[str(k) for k in keys], top=values, width=0.5)

        p.xaxis.axis_label = x_label
        p.yaxis.axis_label = y_label

        script, div = components(p)
        return script, div


    def plot_hbars_for_dict(self, data_dict, title, x_label, y_label):
        keys = list(data_dict.keys())
        values = list(data_dict.values())

        p = figure(
            x_range=[str(k) for k in keys],
            title=title,
            toolbar_location=None,
            tools=""
        )
        p.hbar(x=[str(k) for k in keys], top=values, width=0.5)

        p.xaxis.axis_label = x_label
        p.yaxis.axis_label = y_label

        script, div = components(p)
        return script, div
