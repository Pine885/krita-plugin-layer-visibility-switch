# Layer Visibility Switch

A Krita action plugin that moves layer focus up or down while toggling
visibility, for a quick "solo" pass through a layer stack.

## What it does

- **Switch Visibility Up** hides the active layer and selects the layer above
  it, making that layer visible.
- **Switch Visibility Down** hides the active layer and selects the layer below
  it, making that layer visible.
- Only layers that share the active layer's parent are visited.

This is useful for quickly checking layers one at a time without clicking the
visibility eye for each one.

![switchvisibilitylayer.gif](https://github.com/Pine885/krita-plugin-layer-visibility-switch/blob/main/switchvisibilitylayer.gif)

## Installation

1. In Krita, go to **Tools > Scripts > Import Python Plugin from File...**
2. Select `layer-visibility-switch.zip`.
3. Restart Krita.
4. Go to **Settings > Configure Krita > Python Plugin Manager**, enable
   **Layer Visibility Switch**, and click **OK**.
5. Restart Krita again.

## Keyboard shortcuts

The plugin installs its action definitions automatically. Open **Settings >
Configure Krita > Keyboard Shortcuts**, search for **Layer Visibility Switch**,
and assign keys to **Switch Visibility Up** and **Switch Visibility Down**.

## Compatibility

Krita 5 and Krita 6 development builds are supported.

## Limits

- The action only moves within the active layer's parent group or the top
  level. Use Layer Group Switcher to cross group boundaries.
- At the top or bottom of a group, the action does nothing and leaves the
  active layer visible.
