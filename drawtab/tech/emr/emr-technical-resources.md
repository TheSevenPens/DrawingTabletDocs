# EMR technical resources

## Project Patchouli

* [Project Patchouli](../../resources/project-patchouli.md) ([official documentation](https://patchouli.readthedocs.io/en/latest/)) - An open-source EMR drawing tablet hardware implementation and deep technical documentation project led by Yukidama. Covers coil locating math, back-side ferrite shielding, scan-rate optimization, and reverse-engineered protocols for Wacom Graphire, Intuos 3, Intuos 4 / Pro Pen Gen 1, analog FM EMR, and XP-Pen X3.

## General resources

* Electronics
  * [Sabins - Understanding Inductors](https://youtu.be/d73e3QiMdSU) 2021-01-29
  * [Lesics - The beauty of LC Oscillations!](https://youtu.be/2_y_3_3V-so) 2019-12-23
  * [The Organic Chemistry Tutor - LC Oscillator Tank Circuit](https://youtu.be/nh4q7mIhLrY) 2020-02-14
* Drawing tablets
  * [Digital Art Tablet Guides - The Insides of Some Tablet Pens!](https://digitalarttabletguides.wordpress.com/2019-03-21/a-note-about-tablet-pens/)
  * [rukozhop - Лечение люфта стилуса PW100 от граф. планшета HUION H610PROV2](https://youtu.be/21LObZYVyLs) 2020-01-29 (shows the internals of a Huion PW100 pen)
  * [Satoshi Uchino, et al - A full integration of electromagnetic resonance sensor and capacitive touch sensor into LCD](https://sid.onlinelibrary.wiley.com/doi/abs/10.1002/jsid.777)
  * [Junyi Chen - Technical Description of Drawing Tablet Digitizers](https://junyichen083.commons.gc.cuny.edu/technical-description/)

## Wacom resources

* [Wacom Digitizer Implementation Guide (PDF)](https://fcc.report/FCC-ID/GKR-TP00062BWD/2506839.pdf) ([archived link](https://archive.is/wvuVv))
* [Wacom: EMR Stylus (Electro-magnetic Resonance): How Wacom Pens work](https://community.wacom.com/us/emr-stylus-electro-magnetic-resonance-how-wacom-pens-work/)
* [Wacom: EMR (Electro-Magnetic Resonance) Technology (archived)](https://archive.is/mhHkP)
* [Wacom: How the Wacom cordless, batteryless pen works (PDF)](https://quietpc.sk/instructions/wacom/tech_bam_en.pdf)
* Wacom Patents:
  * [US4786765A](https://patents.google.com/patent/US4786765A/en) (early cordless EMR position & phase/switch detection)
  * [US4878553A](https://patents.google.com/patent/US4878553A/en) / [US4878553B1](https://patents.google.com/patent/US4878553B1/en) (digitizer loop array, circuit & timing diagrams)
  * [US5576502A](https://patents.google.com/patent/US5576502A/en) (variable-capacitor pressure sensor behind stationary core)
  * [US5748110A](https://patents.google.com/patent/US5748110A/en) (tilt detection from loop signal peaks)
* [Wacom: Wacom feel EMR datasheet (PDF)](https://wcm-cdn.wacom.com/-/media/graveyard/wacomdotcom/archived%20images/enterprise/technology-solutions/2015-12-21/f_emr_datasheet_12192015.pdf?la=en&rev=5973a6a064ce4f57b20a049410aed106&hash=A479EA340EE48BD510113192CCC3D271)

## Scanlime resources

* The Scanlime videos are among the deepest examinations of drawing tablet tech available.
* **Scanlime: Your Wacom pen is an Electric Pendulum** ([scanlime - Your Wacom pen is an Electric Pendulum](https://youtu.be/oKVCwPn6OPI) 2016-08-10)
  * 1:10 a tuned LC circuit can act as an EMR pen
* **Scanlime 012: Graphics Tablet Primer for Hackers** ([scanlime - Graphics Tablet Primer for Hackers - scanlime:012](https://youtu.be/nPab7pbOhBY) 2016-07-23)
  * This video shows a Huion H610PRO tablet and a Huion PEN80 (rechargeable) battery-powered pen.
  * Key points at around 24:20
    * 24:22 buttons lower the frequency of the oscillation
    * 24:41 the plastic nib itself is non-magnetic and does not directly affect the coil's inductance
    * 24:44 pressing the plastic nib mechanically moves a small ferrite core inside the coil
    * 24:50 in this PEN80 example, pressing the nib lowers the coil's inductance; with capacitance fixed, the oscillation frequency rises
  * Other points
    * 25:35 Shielding from electromagnetic interference
* **Scanlime 013: Wacom Teardown and Schematic** ([scanlime - Wacom Teardown and Schematic - scanlime:013](https://youtu.be/j4AKwJERxOw) 2016-08-07)
  * Accompanying write-up: [https://scanlime.org/2016/08/scanlime013-wacom-teardown-and-schematic/](https://scanlime.org/2016/08/scanlime013-wacom-teardown-and-schematic/)
* **What’s Inside those Wacoms, And How Can You Use Them In Projects?** ([https://makezine.com/article/maker-news/whats-inside-wacoms-can-use-projects/](https://makezine.com/article/maker-news/whats-inside-wacoms-can-use-projects/)) (archive: [https://archive.is/wip/wr9mn](https://archive.is/wip/wr9mn))
  * Key points:
    * "At this point the Wacom and Huion designs diverge. Huion’s pen \[PEN80] is a single-transistor oscillator. Pressure on the nib changes the frequency from 255 to 266kHz by tuning the inductor, and the two buttons switch to 235 or 245kHz with additional capacitors. The simplest Wacom pen would be a resonant LC circuit tuned to 750kHz. To transmit button and pressure status, an additional digital circuit modulates the resonant damping to send out individual bits of sensor data on each carrier burst."

