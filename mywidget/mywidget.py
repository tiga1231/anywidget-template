import os
import pathlib
from time import time

import anywidget
import numpy as np
import pandas as pd
import torch
# import torch.nn as nn
import traitlets
from traitlets import (Any, Bool, Callable, Dict, Enum, Float, Instance, Int,
                       List, Set, Unicode, default, observe)

from .conversions import numpy2json, pandas2json

# from .PropertyPredictor import PropertyPredictor
# import torch.optim as optim
# from torch.utils.data import DataLoader, TensorDataset


class MyWidget(anywidget.AnyWidget):
    _esm = pathlib.Path(__file__).parent / "js-build" / "mywidget.js"
    _css = pathlib.Path(__file__).parent / "css" / "mywidget.css"

    ## define widget attributes as traitlets
    value = Int(0).tag(sync=True)
    # data = Instance(pd.DataFrame).tag(sync=True, to_json=pandas2json)
    # col_attrs = List([]).tag(sync=True)
    # surrogate = Bool(True).tag(sync=True)
    # width = Float(0).tag(sync=True)

    # ## output / retunables from widget as traitlets
    selected = List([1, 2, 3]).tag(sync=True)
    # dists = List([]).tag(sync=True)
    # curves = Dict({}).tag(sync=True)
    # # curves_updated = Float(0.0).tag(sync=True)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        selected = [10, 20, 30]  # this does not do shit

    @observe("selected")
    def _observe_selected(self, change):
        """response to value change triggered by JavaScript model.set('selected', ...)"""
        print(change.new)
        # custom message to JS can be monitored frm JS via model.on("msg:custom", (msg) => {})
        # self.send(dict(event="trans"))

    def __repr__(self):
        """surpass ipywidget's __repr__() error from attempting to print Pandas DataFrame"""
        return "MyWidget()"
