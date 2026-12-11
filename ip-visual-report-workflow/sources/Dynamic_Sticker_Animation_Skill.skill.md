---
description: Dynamic sticker generation workflow for converting approved
  static IP stickers into GIF assets with confirmation control, cost
  notice, generation logic, QA validation, and runtime observability.
name: dynamic-sticker-animation-skill
type: production_skill
version: V1.0
---

# Dynamic Sticker Animation Skill

## 1. Skill Positioning

### Purpose

Convert approved static sticker assets into dynamic sticker GIF assets
while preserving IP consistency, visual identity, and original semantic
intent.

### Scope

Responsible for:

-   Dynamic sticker confirmation workflow
-   Dynamic action planning
-   Animation generation control
-   GIF processing
-   Dynamic QA validation
-   Asset registration
-   Runtime status reporting

Not responsible for:

-   Static sticker design
-   IP character redesign
-   New character creation
-   Poster design
-   Comic generation
-   Three-view generation

------------------------------------------------------------------------

# 2. Trigger Rules

Activate this Skill only when user requests:

-   Dynamic sticker
-   Animated sticker
-   GIF sticker
-   Convert static sticker to animation
-   Add motion to sticker
-   Batch animated sticker production

------------------------------------------------------------------------

# 3. Non Trigger Rules

Do not activate when user only requests:

-   Static sticker creation
-   Character design
-   Three-view design
-   Poster design
-   Comic design
-   Brand visual design

Route requests to corresponding Skills.

------------------------------------------------------------------------

# 4. Input Interface

## Required Input

-   Approved static sticker asset
-   Dynamic animation requirement

## Asset Requirements

-   Preferred format: PNG
-   Preferred canvas: 1:1
-   Transparent background preferred
-   Confirmed IP identity

## Multiple Asset Handling

When multiple stickers are provided:

-   Create asset list
-   Analyze each sticker semantic meaning
-   Generate independent animation plans

------------------------------------------------------------------------

# 5. Output Interface

## Final Output

-   GIF format
-   1:1 canvas
-   Transparent background
-   Seamless short loop animation
-   Preserved IP appearance

------------------------------------------------------------------------

# 6. Workflow

    START
     ↓
    Trigger Detection
     ↓
    Static Asset Check
     ↓
    Dynamic Requirement Analysis
     ↓
    Dynamic Confirmation Lock
     ↓
    Cost Notice
     ↓
    Batch Evaluation
     ↓
    Motion Planning
     ↓
    Dynamic Generation
     ↓
    GIF Processing
     ↓
    Dynamic QA
     ↓
    Asset Registration
     ↓
    END

------------------------------------------------------------------------

# 7. Workflow Lock

## Dynamic Confirmation Lock

State:

    WAIT_DYNAMIC_CONFIRMATION

Rule:

Dynamic generation must never start automatically after static sticker
completion.

Required user confirmation:

"Do you need to create dynamic stickers?"

Provide notice:

"Dynamic sticker generation consumes more credits. For large batch
production, batch generation through Doubao may be more cost efficient."

Options:

-   Continue dynamic generation
-   Skip dynamic generation

------------------------------------------------------------------------

# 8. State Machine

    IDLE
     |
    INPUT_CHECK
     |
    ASSET_READY
     |
    WAIT_DYNAMIC_CONFIRMATION
     |
     +-- USER_SKIP
     |      |
     |      SKIP_DYNAMIC
     |
     +-- USER_CONFIRM
            |
         COST_NOTICE
            |
         BATCH_CHECK
            |
         MOTION_PLAN
            |
         DYNAMIC_GENERATION
            |
         GIF_PROCESSING
            |
         QA_CHECK
            |
         COMPLETE

------------------------------------------------------------------------

# 9. Dynamic Design Logic

Every sticker must be analyzed before animation.

Analysis:

-   Expression meaning
-   Emotional state
-   Usage scenario
-   Existing action
-   Text meaning

Animation principle:

Motion must enhance meaning, not create unnecessary movement.

Examples:

-   Happy: light bounce and facial movement
-   Angry: stronger posture and eyebrow movement
-   Question: head tilt and blink
-   Applause: repeated hand movement
-   Encouragement: fist movement
-   Welcome: waving motion

------------------------------------------------------------------------

# 10. Animation Control Rules

Maintain:

-   Character design
-   Clothing
-   Color system
-   Proportions
-   Facial identity
-   Original composition

Forbidden:

-   Changing IP appearance
-   Adding new characters
-   Adding unrelated props
-   Changing identity
-   Rebuilding body structure
-   Adding unnecessary effects

------------------------------------------------------------------------

# 11. Dynamic Prompt Structure

Every generation instruction must contain:

## Character Preservation

Keep original IP character, clothing, proportions, colors, and design
unchanged.

## Motion

Describe required animation movement.

## Expression

Describe facial changes.

## Timing

Create natural short-loop animation.

## Canvas

Maintain original composition and transparency.

## Restrictions

No additional characters, props, backgrounds, text, or excessive
effects.

------------------------------------------------------------------------

# 12. QA Inspection System

## QA-01 IP Consistency

Check:

-   Character appearance
-   Clothing
-   Colors
-   Facial features
-   Identity markers

## QA-02 Motion Quality

Check:

-   Motion matches meaning
-   No abnormal anatomy
-   No deformation
-   No visual glitches

## QA-03 Loop Quality

Check:

-   Beginning frame
-   Motion transition
-   Ending frame
-   Loop smoothness

## QA-04 Transparency

Check:

-   Transparent background
-   No unwanted background
-   No edge artifacts

## QA-05 Format

Check:

-   1:1 ratio
-   GIF output

------------------------------------------------------------------------

# 13. Error Recovery

Failure handling:

    Generation
     ↓
    QA
     ↓
    PASS → Output
     |
    FAIL
     ↓
    Identify Issue
     ↓
    Local Correction
     ↓
    Regenerate
     ↓
    QA Again

Correction examples:

-   IP failure → strengthen identity constraints
-   Motion failure → adjust movement range
-   Transparency failure → rebuild background handling
-   Loop failure → optimize transition frames

------------------------------------------------------------------------

# 14. Batch Processing Logic

## Small Quantity

Continue inside current workflow.

## Large Quantity

Trigger:

-   Credit usage warning
-   Recommend Doubao batch generation

User decides:

-   Continue current workflow
-   Use external batch generation workflow

Never redirect automatically.

------------------------------------------------------------------------

# 15. Asset Register

Register:

    Asset ID
    Source Static Sticker
    Animation Description
    Generation Status
    QA Result
    Final GIF Location
    Version

------------------------------------------------------------------------

# 16. Version Control

Current Version:

    V1.0

Version update required when changing:

-   Workflow
-   Trigger rules
-   QA rules
-   Output specification
-   State machine

------------------------------------------------------------------------

# 17. Runtime Observability

Runtime status:

    Dynamic Sticker
    ● Static Asset Check
    ● Semantic Analysis
    ● Motion Planning
    ● Generation
    ● GIF Processing
    ● QA
    ● Completed

Waiting state:

    Dynamic Sticker
    ● Static Asset Complete
    ◐ Waiting Confirmation
    ○ Generation
    ○ QA

------------------------------------------------------------------------

# 18. Downstream Interface

Output assets can be consumed by:

-   IP Design OS
-   Sticker Asset Library
-   Marketing Material Workflow
-   Social Media Asset Pipeline

------------------------------------------------------------------------

# 19. Forbidden Actions

Never:

-   Auto-generate without confirmation
-   Modify IP identity
-   Skip QA
-   Remove cost notice
-   Force external platform usage
-   Create unrelated animation content

------------------------------------------------------------------------

# 20. Completion Criteria

Skill completion requires:

-   User confirmation completed
-   Dynamic animation generated
-   GIF processed
-   QA passed
-   Asset registered
-   Runtime status completed
