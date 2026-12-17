# Cricket Insights AI --- V1 UX, Design & Frontend Specification

**Product:** Cricket Insights AI\
**Team identity:** Red Wings\
**Document purpose:** Capture the V1 product experience, visual
direction, roles, UX decisions, and frontend technology choices agreed
during design planning.\
**Status:** V1 direction agreed; implementation begins after inspection
of the existing frontend.

------------------------------------------------------------------------

## 1. Product vision

Cricket Insights AI is a private, responsive web application that lets
authorized Red Wings members ask natural-language questions about
historical cricket performance and generate team or player reports.

The product combines:

-   A React web experience for users.
-   A FastAPI backend.
-   Deterministic Python cricket analytics.
-   The OpenAI Responses API with tool calling to understand questions,
    select analytics tools, and explain verified results.
-   CricHeroes scorecard PDFs uploaded and registered by authorized
    administrators.

The primary experience is the **AI Assistant**. Match registration is a
separate administrative capability.

### Product principles

1.  Make asking cricket questions the central user experience.
2.  Keep V1 simple and avoid unnecessary features.
3.  Preserve the existing backend and analytics architecture.
4.  Use Python for deterministic calculations; the LLM must not invent
    or independently calculate statistics.
5.  Make the website responsive across mobile, tablet, laptop, and
    desktop.
6.  Prioritize readability, speed, accessibility, and a premium visual
    experience.
7.  Inspect and reuse existing frontend code before making changes.

------------------------------------------------------------------------

## 2. V1 roles and permissions

V1 will use two roles: `ADMIN` and `USER`.

  Capability                          Admin   Normal user
  ---------------------------------- ------- -------------
  Sign in                              Yes        Yes
  Upload CricHeroes scorecards         Yes        No
  Register matches in the database     Yes        No
  Ask questions in AI Assistant        Yes        Yes
  Team performance analytics           Yes        Yes
  Player performance analytics         Yes        Yes
  Single-match analysis                Yes        Yes
  Multiple-match analysis              Yes        Yes
  Generate team reports                Yes        Yes
  Generate player reports              Yes        Yes

**Important:** V1 intentionally allows both roles to ask any supported
cricket analytics question and generate team or player reports. The role
distinction is currently limited to match data management.

All authorization must be enforced by FastAPI. Hiding an admin menu item
in React is not sufficient security.

------------------------------------------------------------------------

## 3. User access and account provisioning

### V1 access model: Admin-created accounts

The application will be private and invitation-only. Public
self-registration will not be available in V1.

1.  An administrator creates a user account.
2.  The administrator assigns the `ADMIN` or `USER` role.
3.  The user receives their login details through a secure channel.
4.  The user signs in to access the application.
5.  An administrator can deactivate an account when access should be
    revoked.

### Login experience

The login screen should use the Red Wings brand identity and the same
premium visual language as the main application.

Expected elements:

-   Red Wings logo.
-   Cricket Insights AI product name.
-   Registered email field.
-   Password field.
-   Sign-in action.
-   Clear validation and authentication error states.
-   A short message that access is restricted to authorized Red Wings
    members.

### Security requirements

-   Store passwords using a secure password-hashing algorithm; never
    store plaintext passwords.
-   Use HTTPS in production.
-   Protect authenticated endpoints.
-   Validate account status and role on the backend.
-   Apply authorization checks to every admin-only match-management
    endpoint.
-   Keep OpenAI and other server secrets on the backend.
-   Use secure session/token handling and appropriate token expiry.
-   Apply login rate limiting and safe error messages.
-   Do not rely on client-side role checks for security.

The exact authentication implementation should be selected after
inspecting the existing backend and database.

------------------------------------------------------------------------

## 4. V1 application structure and navigation

The application has two primary sections:

1.  **AI Assistant** --- available to admins and normal users.
2.  **Match Management** --- visible and accessible only to admins.

### Desktop navigation

Use a persistent left sidebar containing:

-   Red Wings logo and Cricket Insights AI branding.
-   AI Assistant navigation item.
-   Match Management navigation item (admin only).
-   Recent chats / conversation history area, if supported by the
    existing implementation.
-   User profile and account actions at the bottom.

The active navigation item should be visually distinct but restrained.

### Mobile navigation

-   Use a compact top header.
-   Show the logo or a compact brand mark.
-   Provide a hamburger control that opens a slide-out navigation
    drawer.
-   Include the same role-aware navigation items as desktop.
-   Keep the chat experience full-screen when the drawer is closed.
-   Do not keep a permanent sidebar on narrow screens.

### Navigation consistency

The desktop sidebar and mobile drawer should expose the same
destinations. Only the presentation changes by viewport size.

------------------------------------------------------------------------

## 5. AI Assistant UX

The AI Assistant is the primary V1 screen and should receive the most
design attention.

### Welcome / empty state

The initial state should:

-   Display a concise welcome headline.
-   Explain that users can explore team and player performance.
-   Offer a small number of suggested question prompts.
-   Make the message composer the most prominent interactive element.
-   Avoid filling the screen with dashboard widgets or decorative cards.

Example headline:

> Every match tells a story.

Example supporting copy:

> Explore team performance, uncover player insights, and discover
> patterns across every match.

Example suggested prompts:

-   Team performance across matches.
-   Individual player performance.
-   Batting and bowling insights.
-   Generate a team or player report.

These are prompt suggestions only; the assistant must use the existing
supported analytics and tools.

### Conversation state

The chat experience should support:

-   User messages.
-   Assistant responses.
-   Multi-turn conversation during the session.
-   Loading / thinking state while the backend processes a request.
-   Clear API and network error states.
-   Retry where appropriate.
-   Scroll-to-latest-message behaviour.
-   A message composer that remains easy to reach.
-   Markdown rendering for headings, paragraphs, lists, and tables.
-   Readable structured analytics output.

### Analytics response presentation

Cricket answers can contain rankings, metrics, and explanations.
Responses should support:

-   Markdown tables for rankings and comparisons.
-   Lists for findings and recommendations.
-   Clear labels and units for cricket metrics.
-   Sensible horizontal overflow handling for wide tables on small
    screens.
-   Clear distinction between verified analytics results and the LLM's
    explanation.

Do not use translucent glass behind dense tables or long text. Keep data
surfaces solid and readable.

### Message composer

The composer should be a distinctive, rounded surface with:

-   A subtle glass-like or reflective treatment.
-   A clear text-entry area.
-   A prominent but restrained crimson send button.
-   Touch-friendly controls.
-   Appropriate spacing around the mobile keyboard and safe areas.

------------------------------------------------------------------------

## 6. Admin Match Management UX

Match Management is an admin-only section used to add historical match
data to the database.

### V1 capabilities

-   Upload a CricHeroes scorecard PDF.
-   Register/import the match into the database using the existing
    backend workflow.
-   Show upload and processing progress.
-   Display success or failure feedback.
-   Show registered match history, if supported by the existing API/data
    model.

### Suggested page structure

1.  Page title: **Match Management**
2.  Short explanatory text.
3.  **Register New Match** section.
4.  PDF upload/drop zone with browse action.
5.  Register/import action.
6.  Processing, success, and error states.
7.  Recent/registered matches list or table.

### UX guidance

-   Keep the registration workflow focused and easy to understand.
-   Use a clear upload area with a dashed or subtle outlined border.
-   Use solid surfaces for form fields and match data.
-   Avoid decorative dashboard statistics unless real backend data and a
    clear user need justify them.
-   Do not show fake match counts or sample records in the production
    UI.
-   Prevent duplicate or invalid registrations according to backend
    validation.
-   Explain processing failures in user-friendly language while
    retaining useful technical details in logs.

Normal users must not see or access this section. FastAPI must
independently reject unauthorized requests to match-management
endpoints.

------------------------------------------------------------------------

## 7. Visual identity and design direction

### Chosen direction

**Apple-inspired luxury minimalism for a premium sports-intelligence
technology product.**

The website should feel like a sophisticated AI product, not:

-   A generic admin dashboard template.
-   A restaurant, hotel, or furniture website.
-   A gaming interface with excessive neon.
-   A traditional cricket score website.
-   A decorative luxury brand website with excessive gold or ornamental
    styling.

The Red Wings identity should be present without overwhelming the
product experience.

### Brand asset

Use the actual Red Wings wing-and-wheel emblem supplied by the user.

Branding rules:

-   Do not replace the team emblem with a crown or unrelated symbol.
-   Use the emblem in the application header/sidebar and login screen.
-   Prefer a clean transparent asset for dark backgrounds.
-   Prepare suitable variants for normal display, compact/mobile
    display, and favicon use when source assets are available.
-   The supplied image appears to have a white background and may need a
    transparent, higher-resolution or vector version for
    production-quality use. Do not invent a new logo.

### Colour direction

The palette below is a proposed digital interpretation of the Red Wings
jersey and logo. Exact values can be tuned after inspecting the source
logo asset.

  -----------------------------------------------------------------------
  Token                   Suggested value         Use
  ----------------------- ----------------------- -----------------------
  Obsidian navy           `#0B1020`               Main application
                                                  background

  Midnight slate          `#151D30`               Main content surfaces

  Steel / sapphire blue   `#283957`               Secondary surfaces and
                                                  subtle blue depth

  Crimson red             `#A72B3A`               Primary actions and
                                                  selected accents

  Soft white              `#E9EDF4`               Main text

  Muted slate             `#9BAAC0`               Secondary text and
                                                  metadata

  Champagne gold          `#B99A60`               Optional, very
                                                  restrained highlights
                                                  such as achievements
  -----------------------------------------------------------------------

### Colour usage principles

-   Navy is the dominant colour.
-   Crimson is reserved for important actions and selected states.
-   Blue provides depth and subtle highlights.
-   Gold is optional and very limited; it must not become a dominant
    brand colour.
-   Maintain sufficient text contrast.
-   Avoid bright neon effects and excessive gradients.

------------------------------------------------------------------------

### Approved visual reference — source of truth

The image below is the approved V1 visual reference for the Cricket Insights AI
experience. It captures the agreed desktop AI Assistant, desktop Match
Management, mobile home, mobile conversation, mobile match upload, and mobile
navigation drawer.

![Approved Cricket Insights AI V1 desktop and mobile UX reference](Cricket_Insights_AI_V1_UX_Reference.png)

**Implementation rule:** Treat this reference as the visual source of truth.
Build the responsive website to match its overall composition, hierarchy,
spacing, navigation, component placement, and Red Wings brand treatment.
Do not introduce a different visual theme or redesign the experience during
implementation. Responsive adaptations are expected, but they should preserve
the same design language and intent. If a technical or accessibility
constraint requires a deviation, explain it and agree on the change before
implementing it.

## 8. Liquid Glass, rounded corners, and surfaces

Use a **hybrid design system**: mostly clean, solid content surfaces
with selective Liquid Glass details.

Liquid Glass should support hierarchy and interaction, not reduce
readability.

### Use subtle glass effects for

-   Sidebar/navigation surfaces.
-   Header surfaces where appropriate.
-   Floating message composer.
-   Selected floating controls and overlays.
-   Small interactive prompt cards, if they remain readable.

### Avoid glass effects for

-   Long AI responses.
-   Dense analytics tables.
-   Rankings and statistical data.
-   Form fields where clarity is important.
-   Match history tables.
-   Any surface where transparency makes text or data harder to read.

### Shape language

Use smooth, generous rounded corners inspired by Apple's modern
interface design.

Suggested starting values:

  Component          Suggested radius
  ---------------- ------------------
  Small controls             10--14px
  Buttons                    12--16px
  Cards                      16--20px
  Main panels                20--26px
  Composer                   22--28px

Use consistent corner treatments. Avoid making every control fully
pill-shaped.

### Depth and effects

-   Subtle layered surfaces.
-   Thin, low-contrast borders.
-   Soft shadows.
-   Restrained blue reflections.
-   Smooth, short transitions.
-   No persistent heavy blur across the entire page.

Glass blur and shadows should be tested on mobile devices and reduced
where they affect performance.

------------------------------------------------------------------------

## 9. Typography and content

The visual style should be clean and technology-focused.

-   Use a modern sans-serif typeface such as Geist or Inter, subject to
    availability and licensing.
-   Use strong but restrained heading hierarchy.
-   Keep body text highly readable.
-   Use consistent font weights and line heights.
-   Use tabular numerals for statistics where appropriate.
-   Avoid serif-heavy or ornamental typography.

Content should be direct and useful. Avoid excessive marketing copy
inside the working chat experience.

------------------------------------------------------------------------

## 10. Responsive website requirements

Cricket Insights AI will be a **single responsive website**, not
separate mobile and desktop applications.

It must adapt to the available viewport width and height.

Suggested initial breakpoints:

  -----------------------------------------------------------------------
  Viewport                Starting range          Behaviour
  ----------------------- ----------------------- -----------------------
  Mobile                  Below 640px             Full-screen chat;
                                                  navigation drawer

  Tablet                  640px--1023px           Flexible content;
                                                  collapsible/drawer
                                                  navigation

  Desktop                 1024px and above        Sidebar and spacious
                                                  content workspace
  -----------------------------------------------------------------------

Breakpoints are starting points, not rigid device categories. Layouts
should respond to available space.

### Responsive requirements

-   Use a mobile-first layout approach.
-   Prevent horizontal page overflow.
-   Use flexible widths and sensible maximum content widths.
-   Keep buttons and interactive controls touch-friendly.
-   Account for mobile browser viewport behaviour and safe areas.
-   Keep the composer accessible above the mobile keyboard.
-   Allow wide analytics tables to scroll horizontally within their own
    container.
-   Stack admin form fields appropriately on narrow screens.
-   Ensure navigation, dialogs, and upload flows work on touch devices.
-   Test portrait and landscape layouts where practical.

------------------------------------------------------------------------

## 11. Frontend technology stack

The existing frontend is React + TypeScript + Vite. Preserve this
foundation.

  -----------------------------------------------------------------------
  Layer                   Selected / proposed     Responsibility
                          technology              
  ----------------------- ----------------------- -----------------------
  UI framework            React                   Component-based UI

  Language                TypeScript              Type safety

  Build tool              Vite                    Development and
                                                  production build

  Styling                 Tailwind CSS 4          Responsive styling and
                          (proposed)              design tokens

  UI components           shadcn/ui (proposed)    Reusable accessible
                                                  component foundation

  Icons                   Lucide React (proposed) Consistent interface
                                                  icons

  Charts                  Recharts (future/when   Analytics
                          needed)                 visualizations

  Animation               CSS transitions         Subtle interaction
                          initially; Motion only  effects
                          if justified            

  Backend integration     Existing FastAPI API    Chat and
                                                  match-management
                                                  requests
  -----------------------------------------------------------------------

### Dependency discipline

Before installing or upgrading anything:

1.  Inspect `frontend/package.json`.
2.  Inspect the current React, TypeScript, and Vite versions.
3.  Inspect existing styling and component libraries.
4.  Check compatibility with Tailwind CSS 4 and shadcn/ui.
5.  Reuse existing dependencies where reasonable.
6.  Avoid adding a library for a feature that can be implemented simply
    with the existing stack.

Do not introduce a new framework or rebuild the frontend without a clear
need.

------------------------------------------------------------------------

## 12. Existing application architecture

The established backend architecture remains unchanged:

``` text
React + TypeScript frontend
          |
          v
       FastAPI
          |
          v
  cricket_assistant.py
          |
          v
 OpenAI Responses API
     (tool calling)
          |
          v
    tool_executor.py
          |
          v
 Python cricket analytics
          |
          v
 Verified results and LLM explanation
          |
          v
       React UI
```

Match registration is an admin-only data-management workflow that uses
the existing or planned FastAPI upload/registration endpoints.

Authentication and authorization should be added around the
application/API without moving deterministic cricket calculations into
the frontend or LLM.

------------------------------------------------------------------------

## 13. V1 implementation scope

### In scope

-   Inspect and understand the existing React frontend.
-   Establish shared design tokens and visual foundations.
-   Build/reuse the responsive application shell.
-   Add role-aware sidebar and mobile navigation drawer.
-   Build/reuse the AI chat interface.
-   Connect React to the existing FastAPI chat endpoint.
-   Display user questions and assistant responses.
-   Handle loading, network, and API error states.
-   Render Markdown and analytics tables.
-   Add admin-only Match Management navigation and screen.
-   Support CricHeroes PDF upload and match registration through the
    backend.
-   Implement private admin-created user accounts and sign-in, aligned
    with existing backend capabilities.
-   Enforce backend authorization.
-   Test real cricket questions end to end on desktop and mobile
    layouts.

### Out of scope unless already implemented and required

-   Public self-registration.
-   Social login.
-   Complex organization/team tenancy.
-   Separate native mobile applications.
-   Advanced dashboard pages.
-   Unnecessary charts or visualizations.
-   New analytics features beyond the completed backend capabilities.
-   Major backend architecture changes.
-   Feature expansion before V1 is working.

------------------------------------------------------------------------

## 14. Development workflow and collaboration preferences

Implementation should proceed incrementally.

1.  Inspect existing code before proposing changes.
2.  Reuse the current project structure wherever possible.
3.  Make one focused code change at a time.
4.  Explain why each change is needed.
5.  Review the user's implementation before moving to the next change.
6.  Use TypeScript/JavaScript comparisons when explaining Python or
    React concepts.
7.  Avoid unnecessary architecture changes and feature creep.
8.  Finish the V1 experience before proposing enhancements.

### First inspection targets

Start by reviewing:

-   `frontend/src/features/ChatPage.tsx`
-   `frontend/src/app/App.tsx`
-   `frontend/package.json`
-   Relevant files under `frontend/src/features/chat`
-   Relevant files under `frontend/src/features/services`
-   Relevant files under `frontend/src/features/types`
-   Existing app layout and CSS files under `frontend/src/app`

Do not rebuild the frontend blindly. Identify what already exists and
what is missing.

------------------------------------------------------------------------

## 15. Day 4 implementation sequence

1.  **Step 1 --- Inspect frontend:** Review existing pages, components,
    types, services, CSS, and dependencies.
2.  **Step 2 --- Design foundation:** Add or adapt design tokens,
    typography, colour palette, spacing, and responsive foundations.
3.  **Step 3 --- Application shell:** Implement shared
    header/sidebar/content layout and mobile navigation.
4.  **Step 4 --- AI Assistant UI:** Implement welcome state, chat
    messages, composer, loading, errors, and Markdown responses.
5.  **Step 5 --- Admin Match Management UI:** Implement the admin-only
    upload and registration experience.
6.  **Step 6 --- API integration:** Connect the UI to the existing
    FastAPI endpoints.
7.  **Step 7 --- End-to-end testing:** Test real cricket questions,
    reports, upload/registration, permissions, and responsive layouts.

------------------------------------------------------------------------

## 16. V1 acceptance checklist

### Access and roles

-   [ ] Unauthenticated visitors cannot access protected application
    screens or APIs.
-   [ ] Admin-created accounts can sign in.
-   [ ] Admin and normal-user roles are recognized by the backend.
-   [ ] Only admins can upload and register matches.
-   [ ] Both roles can use the AI Assistant and supported
    analytics/report capabilities.
-   [ ] Deactivated accounts cannot continue accessing protected APIs.

### AI Assistant

-   [ ] Welcome screen and suggested prompts display correctly.
-   [ ] Users can submit cricket questions.
-   [ ] Loading state is visible while a request is processing.
-   [ ] User and assistant messages render correctly.
-   [ ] Markdown tables and lists are readable.
-   [ ] API/network errors are handled clearly.
-   [ ] Conversation scrolling and composer behaviour work correctly.

### Match Management

-   [ ] Match Management is visible only to admins.
-   [ ] Admin can select/upload a CricHeroes PDF.
-   [ ] Upload/registration progress is communicated.
-   [ ] Success and failure states are clear.
-   [ ] Registered match data is reflected from the backend.
-   [ ] Non-admin API requests are rejected.

### Design and responsiveness

-   [ ] Actual Red Wings logo is used.
-   [ ] Midnight navy, restrained crimson, and sapphire accents are
    consistent.
-   [ ] Glass effects are selective and do not reduce readability.
-   [ ] Rounded corner treatments are consistent.
-   [ ] Desktop sidebar works.
-   [ ] Tablet layout adapts appropriately.
-   [ ] Mobile drawer and full-screen chat work.
-   [ ] No unintended horizontal page overflow.
-   [ ] Tables and forms remain usable on small screens.

------------------------------------------------------------------------

## 17. Agreed V1 decisions at a glance

-   **Product:** Cricket Insights AI --- Red Wings.
-   **Experience:** Private, responsive web application.
-   **Primary screen:** AI Assistant.
-   **Admin screen:** Match Management.
-   **Roles:** `ADMIN` and `USER`.
-   **Account creation:** Admin-created accounts; no public registration
    in V1.
-   **Analytics access:** Both roles can ask supported questions and
    generate team/player reports.
-   **Match data management:** Admin only.
-   **Visual direction:** Apple-inspired luxury minimalism for a premium
    sports-intelligence product.
-   **Brand mark:** User-provided Red Wings wing-and-wheel logo.
-   **Theme:** Midnight navy with restrained crimson and sapphire
    accents; optional minimal champagne-gold details.
-   **Surface style:** Selective Liquid Glass with clean solid content
    surfaces.
-   **Frontend:** Existing React + TypeScript + Vite; Tailwind CSS 4 and
    shadcn/ui are proposed after dependency inspection.
-   **Backend:** Existing Python + FastAPI + OpenAI Responses API +
    deterministic analytics architecture.
-   **Working method:** Inspect first; one code change at a time;
    complete V1 before expanding scope.

------------------------------------------------------------------------

**Implementation rule:** This document records the agreed V1 direction.
Existing source code, API contracts, and actual backend capabilities
remain the implementation source of truth. Where this document describes
a proposed feature that does not yet exist, inspect and confirm the
backend contract before building the frontend around it.
