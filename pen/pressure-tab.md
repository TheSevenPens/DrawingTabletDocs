# pressure tab

<figure><img src="../.gitbook/assets/image (11).png" alt=""><figcaption><p>pen page > pressure tab</p></figcaption></figure>

* Choose **Enabled** or **Disabled**. **Enabled** sends apps how hard you press. **Disabled** sends none, so strokes are flat. The choice is greyed out while the pen presses like a mouse.
* Adjust the pressure curve with the three preset thumbnails (Soft, linear and Hard), the **Softness** slider, the **Deadzone** slider, and the nodes on the curve itself. While pressure is disabled, or the pen presses like a mouse, the curve has no effect, and the tab says so.
  * **Softness** is how much the curve bends. Negative is firmer and positive is lighter. It is the same setting as dragging the amber node in the middle of the curve up or down.
  * **Deadzone** is how hard the pen must press before it registers. It is the same setting as dragging the pink node at the lower left of the curve sideways, so moving either one moves the other. Dragging that node up or down sets the lowest pressure that apps receive, which has no slider of its own.
* Adjust **Pressure smoothing** to steady a pressure that jumps around, at the cost of a little lag.
* Each of the **Softness**, **Deadzone** and **Pressure smoothing** sliders has a reset arrow beside its value. It lights up once the value is off its default, and clicking it puts the slider back to no change: a straight curve, no deadzone, no smoothing.
* Test the settings with the drawing previews, which draw with the raw pressure and with the processed pressure side by side, and the live **raw** and **processed** readouts.
