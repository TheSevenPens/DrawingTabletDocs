# Health page

The **health** page, in the corner of the window, lists anything that isn't set up the way it should be. When there is something to report, a number beside its name says how many findings there are, and its colour and icon show how serious the worst one is. When there is nothing, there is just the word.

<figure><img src="../.gitbook/assets/image (25).png" alt=""><figcaption><p>health page</p></figcaption></figure>

Under the heading a line says how many findings there are, worst first, or "Nothing needs attention." While OTA is still checking it says "Checking…", and if the check couldn't run it says "Couldn't check." rather than claiming all is well.

Each finding is a card. A small label above its title says how serious it is:

* **BROKEN**: something required is missing, so core features won't work.
* **MISCONFIGURED**: something is set up wrongly, so a feature won't behave as you'd expect.
* **SUGGESTION**: it works, but it isn't the recommended setup.
* **INFORMATION**: nothing is wrong. It is a heads-up about a choice you made that changes how things behave.

Most cards have a button, such as **Review** or **Review and fix**. It either takes you to where the problem can be fixed or fixes it for you.

**Experimental feature is on: hold a button to draw**

This information card shows while the pen of a connected tablet is set to draw only while you hold one of its buttons. If your pen moves the pointer but won't click or draw, this may be why. **Turn off** makes the pen draw normally again, and **Review** opens the [pen buttons tab](pen/buttons-tab.md), where the setting is. The card is marked MISCONFIGURED if the pen doesn't have the chosen button, because then it can't draw at all.
