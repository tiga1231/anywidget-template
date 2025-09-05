import * as d3 from "d3";

import {splom_gl2, C, cumulative_sum, clip, lines} from "./vis.js";

function render({model, el}) {
    console.log("model", model);
    console.log("el", el);
    //UI dimensions
    let ui_width = model.get("width") || el.getBoundingClientRect().width;
    let ui_height = ui_width * 0.618;
    d3.select(el)
        .style("width", `${ui_width}px`)
        .style("height", `${ui_height}px`);

    //UI layout
    // <div (el)>
    // </div>
    let button = document.createElement("button");
    button.innerHTML = `count is ${model.get("value")}`;
    button.addEventListener("click", () => {
        model.set("value", model.get("value") + 2);
        model.save_changes();
    });
    model.on("change:value", () => {
        button.innerHTML = `count is ${model.get("value")}`;
        console.log("button", Math.random());
    });
    el.classList.add("counter-widget");
    el.appendChild(button);

    return el;

    //data
    let data = model.get("data");

    model.on("change:curves", function () {});

    d3.select("body").on("keydown", function (event) {
        const key = event.key;
        const keyCode = event.keyCode;
        //Key press ("s") toggles surrogate curve visibility.
        if (key === "s") {
        }
        console.log("Key pressed:", key, "Key code:", keyCode);
        // Add your logic here based on the key press
    });
}
