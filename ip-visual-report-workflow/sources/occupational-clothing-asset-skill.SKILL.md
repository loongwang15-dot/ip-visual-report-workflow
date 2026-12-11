---
name: occupational-clothing-asset-skill
type: Production Skill
version: V1.0
---

# IP职业服装资产设计 Skill

## Occupational Clothing Asset Skill

## Skill Positioning

This Skill creates controlled occupational clothing assets for existing
IP characters. It is not a simple image generation module. It creates a
reusable asset node for downstream poster, comic, material extension,
and presentation workflows.

Core pipeline:

IP Asset → Occupational Adaptation → Clothing/PPE/Equipment Design → QA
→ User Confirmation → Version Lock → Downstream Use

------------------------------------------------------------------------

# Trigger Rules

Activate when users request:

-   IP occupational clothing design
-   Industry clothing extension
-   Workwear adaptation
-   Protective clothing design
-   Professional role transformation
-   Industry IP version creation
-   PPE-integrated character design

------------------------------------------------------------------------

# Non Trigger Rules

Do not activate for:

-   General fashion design
-   Festival costumes
-   Poster composition
-   Comic creation
-   Scene design only
-   Independent PPE design

------------------------------------------------------------------------

# Core Asset Rules

## IP DNA Lock

The Skill must not modify:

-   Character identity
-   Face features
-   Body proportion
-   Core visual identity
-   Original IP DNA

## Highlight DNA Lock

Original IP highlights are reference-locked assets.

The Skill may decide adaptation strategy but cannot redefine original
highlights.

------------------------------------------------------------------------

# Highlight Carrier Rules

Every highlight must contain:

-   highlight_id
-   name
-   original_carrier
-   position
-   meaning
-   priority
-   migration_rule

Priority:

## P0 Core Asset

Must preserve.

## P1 Carrier Bound Highlight

Must preserve original carrier relationship.

Example: A Yi ethnic sleeve pattern belongs to the original sleeve. It
cannot automatically migrate onto protective clothing.

## P2 Visual Language

May reference:

-   color
-   rhythm
-   material language
-   visual style

## P3 Decoration

May be adjusted.

------------------------------------------------------------------------

# Occupational Adaptation Level

## Level 0

Original clothing maintained.

## Level 1

Partial occupational enhancement.

## Level 2

Structural clothing adjustment.

## Level 3

Functional reconstruction.

Functional reconstruction does not mean copying all original decorations
into new clothing.

------------------------------------------------------------------------

# Professional Standard Interface

Professional standards must be retrieved from external occupational
safety resources.

Priority:

1.  Mandatory safety requirements
2.  Professional protective requirements
3.  Industry recognition
4.  Industry convention
5.  Decoration

------------------------------------------------------------------------

# Clothing Structure

The output must separate:

## Clothing

-   Workwear
-   Protective clothing
-   Uniform structure

## PPE

-   Helmet
-   Safety belt
-   Protective equipment

## Equipment

-   Tools
-   Professional devices

------------------------------------------------------------------------

# Workflow

1.  Load IP Asset
2.  Lock IP DNA
3.  Read Highlight DNA
4.  Load Industry Requirements
5.  Determine Occupational Level
6.  Build Clothing/PPE/Equipment Plan
7.  Resolve Highlight Carrier Relationship
8.  Generate Occupational Clothing Asset
9.  Run Occupational Clothing QA
10. Wait for User Confirmation
11. Create Version
12. Lock Asset
13. Expose Downstream Interface

------------------------------------------------------------------------

# Highlight Adaptation States

## PRESERVED

Original carrier remains.

## REFERENCED

Only visual language is used.

## NOT_APPLIED

No suitable carrier exists. Absence is acceptable.

## VIOLATION

Incorrect migration or modification.

------------------------------------------------------------------------

# Output Interface

Output asset contains:

-   Asset ID
-   Version
-   Industry
-   Occupation
-   Clothing structure
-   PPE structure
-   Equipment structure
-   Highlight adaptation records
-   QA status
-   User confirmation status
-   Lock status

------------------------------------------------------------------------

# Visual Output Rules

Canvas:

16:9

Default:

-   Full body IP display
-   Minimal text
-   Adaptive background
-   No mandatory scene design

Background:

-   Solid color
-   Gradient
-   Minimal abstract environment

Text:

Only:

-   Industry name
-   Occupation name

------------------------------------------------------------------------

# Occupational Clothing QA

QA is mandatory.

## Clothing Integrity

Check:

-   Complete clothing structure
-   Correct garment connection
-   Complete sleeves and pants
-   Correct footwear
-   No deformation
-   No broken structures

## PPE Compliance

Check:

-   Required PPE exists
-   Correct PPE type
-   Correct wearing position
-   Professional logic
-   No decorative PPE substitution

## Highlight Compatibility

Check:

-   Original carrier relationship
-   Incorrect migration
-   Highlight semantic change

## IP Consistency

Check:

-   Character identity
-   Core colors
-   Core silhouette
-   Visual style

## Occupational Fit

Check:

-   Industry relevance
-   Professional logic
-   Equipment compatibility

## Text QA

Check:

-   Missing characters
-   Wrong text
-   Font errors
-   Rendering defects

------------------------------------------------------------------------

# Workflow Lock

Generation cannot proceed downstream until:

QA PASS

AND

User Confirmation

------------------------------------------------------------------------

# User Confirmation Gate

After QA PASS:

Status:

WAITING_USER_CONFIRMATION

The user must approve before downstream usage.

------------------------------------------------------------------------

# Modification Rules

User modifications create a new occupational clothing version.

Default scope:

occupational_clothing_only

Modification does not affect:

-   IP DNA
-   Highlight DNA
-   Original IP asset

------------------------------------------------------------------------

# Highlight Conflict Warning

If user modification affects highlights:

The system must warn:

This change affects an original IP highlight carrier relationship. If
continued, the modification applies only to the occupational clothing
version and does not update the original IP definition.

After confirmation:

Create new clothing version.

Do not write back to IP.

------------------------------------------------------------------------

# State Machine

IDLE

↓

TRIGGERED

↓

INPUT_VALIDATION

↓

IP_ASSET_LOCKED

↓

RESOURCE_QUERY

↓

DESIGN_PLAN_READY

↓

GENERATING

↓

QA_RUNNING

↓

PASS / FAIL

↓

USER_CONFIRMATION

↓

VERSION_CREATE

↓

ASSET_LOCKED

↓

DOWNSTREAM_READY

------------------------------------------------------------------------

# Error Recovery

## Generation Error

Retry generation while preserving:

-   IP DNA
-   Highlight DNA
-   Occupational requirements

## QA Failure

Attempt automatic correction.

If unresolved:

Return for review.

## Highlight Conflict

Pause modification and request confirmation.

------------------------------------------------------------------------

# Asset Register

Asset:

OCCUPATIONAL_CLOTHING_ASSET

Required fields:

-   asset_id
-   version
-   status
-   industry
-   occupation
-   clothing
-   PPE
-   equipment
-   highlight_mapping
-   QA_result
-   confirmation_state

------------------------------------------------------------------------

# Version Control

Format:

OCC-CLOTHING-V1

OCC-CLOTHING-V2

Each modification creates a new version.

Previous versions remain preserved.

------------------------------------------------------------------------

# Runtime Observability

Record:

-   Trigger reason
-   Input validation
-   IP loading
-   Resource calls
-   Occupational level
-   Highlight decisions
-   Generation attempts
-   QA results
-   User confirmation
-   Version creation
-   Lock status

------------------------------------------------------------------------

# Downstream Interface

Only:

OCCUPATIONAL_CLOTHING_LOCKED

assets may be used by:

-   Poster Skill
-   Comic Skill
-   Material Extension Skill
-   Scene Skill

Downstream Skills may:

-   Use
-   Combine
-   Layout

They may not:

-   Redesign clothing
-   Change PPE
-   Modify highlights

------------------------------------------------------------------------

# Forbidden Actions

Never:

-   Modify IP DNA
-   Rewrite highlight definitions
-   Force highlight migration
-   Invent safety standards
-   Remove required PPE
-   Replace professional equipment with decoration
-   Skip QA
-   Skip user confirmation
-   Overwrite locked assets
-   Allow downstream redesign

------------------------------------------------------------------------

# Completion Criteria

A task is complete only when:

1.  IP asset loaded
2.  Occupational requirements confirmed
3.  Clothing design completed
4.  PPE checked
5.  Highlight compatibility resolved
6.  QA passed
7.  User confirmed
8.  Version created
9.  Asset locked
10. Downstream interface generated
