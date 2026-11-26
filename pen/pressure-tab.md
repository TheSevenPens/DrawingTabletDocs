# pen pressure tab

On this page, you'll be able to overall control whether pressure is enabled or disabled, and also customize how pressure is treated.

<figure><img src="../.gitbook/assets/image (11).png" alt=""><figcaption><p>pen page > pressure tab</p></figcaption></figure>

The curve

Use the pressure curve to modify how pressure is treated. By default, the pressure curve is set to go from the lower left corner to the upper right corner without any curve or bending. This means that whatever pressure the pen is sending will be sent to all applications. You can control how much the curve bends.&#x20;

Curve amount&#x20;

You can control how much the curve bends. This is also called the softness, by directly moving the orange dot on the curve graph or by changing the softness slider.&#x20;

This is also called the softness, by directly moving the orange dot on the curve graph or by changing the softness slider. You can get the driver to ignore the lower end of pressure by setting the dead zone.&#x20;

The deadzone

You can do that by directly moving the dead zone slider or by dragging the red dot on the pressure curve graph. This is very useful if you have a pen that draws even while it's hovering. And also for some artistic cases, you might like to increase the dead zone to prevent certain weird artifacts when you're drawing at low pressure.&#x20;

Pressure smoothing

The pressure smoothing slider adds a little bit of EMA smoothing to the pressure. It's completely unrelated to the pressure curve. This will be especially useful when you have very sensitive EMR pens that might have slightly erratic pressure when you're getting very close to the initial activation force.&#x20;

What actually is happening to the pressure

To help you understand how pressure is working, this page allows you to see the actual raw pressure value that the driver is getting from the tablet, as well as any result of any transformation of that pressure due to the pressure curve or smoothing. That is called the processed pressure.&#x20;

Testing out the pressure

And then on the right, you can draw in two boxes. If you draw in one box, that same stroke will be reflected in the other box. But the difference between the boxes is that the left box will show you what a stroke will look like with the unprocessed pressure, in other words, the raw pressure. But the box on the right will show you the effects of the pressure curve and smoothing.



*
