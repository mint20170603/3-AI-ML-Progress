# What a public C# version of the game told us

English | [简体中文](README.zh-CN.md)

The binaries show that some functions existed in the original, but not what was in them. For some of these functions, we found a lead in a public C# version of the game. This page lists what we used, and what speaks against it.

**The C# version is a lead, not proof.** Its README says that the code originated from an old mobile version of the game, but not from which one. We found no full record of what changed between the PC version and this code. A function that is empty there may have had contents on the PC. One example: `Zombie::UpdateZombieChimney` is empty in the C# version, but it has code in the original (`534730`) and in the beta 0.9.9.1029 (`51F7D0`).

- **Where:** [qutezsy001/plants-vs-zombies-dot-net](https://gitee.com/qutezsy001/plants-vs-zombies-dot-net), a fork of [mewnojs/plants-vs-zombies-dot-net](https://gitee.com/mewnojs/plants-vs-zombies-dot-net). We read the branch `master` on 2026-12-27. In both, the newest commit was `becafde0c822160df7d2741cf1cac44fe45cd605`. The version in `LawnApp.cs` was `0.0.7.21`.
- **How:** we only read the pages and wrote down facts, such as which function is called with which values. We copied no code and downloaded no files. We wrote the C++ changes on this page ourselves.

## What we used

This compares only the builds of round 464. The flag in the first row is in the source of the ML3, ML4 and [ML7](../r464-ml7/README.md) builds. The call in the constructor of `ScrollbarWidget` is in all of them, also in the ML1 build: our source had it before we read the C# version. The code in the other rows is only in the ML7 build.

| Function | What the C# version does | What we write | What does not fit, or stays open |
|---|---|---|---|
| `Projectile::ProjectileInitialize` | A local flag starts as false, and nothing sets it. At the end, the flag decides between a random first frame and frame 0. | The same. With it, the `goto` of the build of round 423 is not needed. | Between puff and basketball, the C# version has an empty branch for the butter. We found no sign of it in the original, so we leave it out. The name of the flag is our choice. |
| `LawnApp::DoRegisterError` | Opens the dialog `DIALOG_REGISTER_ERROR` with a heading, a text and one button. | The same call. | The `main.pak` of 1.0.0.1051 and the one of the beta 0.9.9.1029 do not contain the two texts. In the files that we read, nothing calls the function. |
| `LawnApp::DoNeedRegisterDialog` | Opens the dialog `DIALOG_PREGAME_NAG` with two buttons, then gives the buttons their labels. | The same calls. | The same two files do not contain the texts. `CanDoRegisterDialog` returns true there and false here. Some of these functions stand in another order. |
| The constructor of `ScrollbarWidget` | At the end, it calls `SetColors` with a table and the number six. | The same. The original has a table that fits, but none of the code. | The C# version gives the table another name. We did not compare the single colors. |
| `ScrollbarWidget::SetButtonImages`, with three images | Sets the normal, the pressed and the disabled image of both buttons. | The same. | |
| `SetThumbImage`, `SetBarImages`, `SetButtonColor` and `DrawThumb` with a rectangle, same class | Store the values, or pass them on. | The same. | |
| `SetButtonColors`, same class | One method passes the table of colors on to both buttons. | The same in both of our forms, with three and with four numbers per color. | The C# version does not show that the PC code used both forms. |
| `RemoveAllWidgets`, same class | Calls the function of the base class. Then it clears the pointers to the two buttons, but only if `doDelete` is true. | The same. | |

The functions of `LawnApp` and `ScrollbarWidget` in this table have their names, parameters and types from the type records of the beta. The C# version only gave us the contents. For the constructor, it agrees with what we had.

## Clues that fit earlier tests

In two functions, the machine code had led us to forms that look unusual. The C# version has something similar in both:

- **Angle and speed in `Zombie::UpdateZombiquarium`.** At the start, the C# version copies the angle (`mVelZ`) and the speed (`mVelX`) into two locals. It changes only these copies and never writes them back. This fits references that were lost in a translation, but it could also be a later change or a mistake. We do not know whether the PC code used references. The regular source uses one for the speed.
- **Four offsets in `Zombie::ZombiquariumFindClosestBrain`.** Of the forms that we tried, only those with at least three of the four offsets (15, 15, 50 and 40) in variables matched both betas. The source of [the ML7 build](../r464-ml7/README.md) has four integer variables, and the regular source has plain numbers. The C# version has four local variables as well, but they are floats.

## Where it did not help

- We found nothing there about the four statements in `CreditScreen::Draw` or the code in the [hesitation trace](../../docs/README.md#terms).
- In `Plant::FindStarFruitTarget`, we found no lead that explains the two unused queries of our source. They still have no origin.
- We did not find the animations of the framework, the update check, the script parser, the cache or the crash report in this project. [The page of the ML7 build](../r464-ml7/README.md#what-is-ours) has what we know about them. It cites another public C# project, a port of the framework.
