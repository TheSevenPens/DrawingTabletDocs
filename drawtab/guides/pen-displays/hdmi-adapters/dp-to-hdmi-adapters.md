# DisplayPort to HDMI adapters

These will be MALE DisplayPort to FEMALE HDMI.

<figure><img src="../../../.gitbook/assets/image (129).png" alt=""><figcaption></figcaption></figure>

DisplayPort is the most popular video port on GPUs, so a DisplayPort-to-HDMI adapter is usually your most reliable option. I've used these many times and found them dependable.

**Quality**: There is no loss in quality when using this kind of adapter.

## DisplayPort connector shapes

DisplayPort comes in more than one shape, and they all do the same job:

* **Full-size DisplayPort** - the most common shape you'll see on a GPU.
* **Mini DisplayPort** - a smaller connector with the same performance and capabilities as full-size DisplayPort.
* **Thunderbolt 1 and Thunderbolt 2** - found on older MacBooks and Apple devices. These ports have the _same shape_ as Mini DisplayPort and are essentially a superset of it, so any Mini DisplayPort adapter will fit and work.

Just make sure the adapter's connector matches the port shape you have.

## Passive vs. active adapters

DisplayPort-to-HDMI adapters come in two types:

* **Passive adapters** have no conversion chip inside. They rely on the computer's DisplayPort port supporting **DisplayPort Dual-Mode (`DP++`)**, which switches the port to output an HDMI signal directly. Passive adapters are inexpensive and work on many standard GPU ports for 1080p, but they can fail with **NO SIGNAL** when:
  * The DisplayPort port does not support `DP++` (common on docks and MST hubs).
  * You are running multiple monitors on a GPU with limited HDMI clock outputs.
  * You need high-bandwidth 4K or higher-refresh-rate modes.
* **Active adapters** contain a built-in signal-conversion chip, so they work on virtually any DisplayPort output (including docks and multi-monitor setups) and handle higher resolutions reliably.

**How to tell if an adapter is active:** You usually cannot tell just by looking at the outside. Check the packaging or look up the model number printed on the adapter - manufacturers almost always advertise the word **"Active"** explicitly because it costs more to make. If the product page does not mention "Active," assume it is passive.

**Recommendation:** When buying a DisplayPort-to-HDMI adapter for a pen display - especially for 4K, a multi-monitor desktop, or a dock - choose an **active** adapter.

**Tips**

* Make sure any adapter you buy meets your needs for your drawing tablet's resolution and refresh rate.
* Most DisplayPort-to-HDMI adapters are **one-way**: make sure it converts **DisplayPort (computer) → HDMI (tablet)**, not HDMI → DisplayPort.

**What I use**

* DisplayPort - for a 4K display up to 240Hz: [https://www.amazon.com/Cable-Matters-102101-BLK-Computer-Adapter/dp/B08XFSLWQF/](https://www.amazon.com/Cable-Matters-102101-BLK-Computer-Adapter/dp/B08XFSLWQF/)
* DisplayPort - for a 1920x1080 display at 60Hz: [https://www.amazon.com/gp/product/B00K2E4T88/](https://www.amazon.com/gp/product/B00K2E4T88/)
* Mini DisplayPort - for a 1920x1080 display at 60Hz: [https://www.amazon.com/gp/product/B00K0UDJFI](https://www.amazon.com/gp/product/B00K0UDJFI)

See also: [Using HDMI adapters with pen displays](./)
