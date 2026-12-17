# Cricket Insights AI --- Project Status

**Last updated:** 17 December 2026\
**Current milestone:** V1\
**Current phase:** Day 4 --- React UI and end-to-end integration

## 1. Project goal

Build a cricket analytics assistant that lets users ask natural-language
questions about the Red Wings cricket team and receive reliable,
data-backed answers. This is also a hands-on learning project for
transitioning into GenAI engineering.

## 2. Technology stack

  Area          Technology
  ------------- ----------------------------------------
  Backend       Python, FastAPI
  Frontend      React, TypeScript, Vite
  GenAI         OpenAI Responses API with tool calling
  Data models   Pydantic
  Source data   CricHeroes scorecard PDFs
  Analytics     Deterministic Python services

## 3. Architecture

``` text
React UI
   |
   v
FastAPI (main.py)
   |
   v
cricket_assistant.py
   |
   v
OpenAI Responses API — LLM selects a tool
   |
   v
tool_executor.py
   |
   v
Python analytics services
   |
   v
Verified analytics result
   |
   v
LLM explanation
   |
   v
FastAPI response → React UI
```

**Core principle:** Python owns numerical calculations. The LLM
interprets the question, selects the appropriate tool, and explains
verified results. The LLM must not invent or independently calculate
cricket statistics.

## 4. Backend progress

### Completed

-   [x] FastAPI backend foundation
-   [x] CricHeroes scorecard PDF parsing into `Match` and `Innings`
    models
-   [x] Pydantic analytics query and result models
-   [x] Shared OpenAI client
-   [x] Structured question parsing using `client.responses.parse()`
-   [x] Tool-calling workflow using `client.responses.create()`
-   [x] Tool dispatch through `tool_executor.py`
-   [x] Batting ranking analytics
-   [x] Bowling ranking analytics
-   [x] Batting opportunity analytics
-   [x] Batting utilisation analytics
-   [x] Player filtering and recent-match selection
-   [x] Utilisation scores calculated against the full player cohort
    before optional player filtering
-   [x] Backend analytics and tool-calling tests performed

### Existing GenAI tools

-   `batting_ranking_tool`
-   `bowling_ranking_tool`
-   `batting_opportunity_tool`
-   `batting_utilisation_tool`

### Utilisation scoring model

  Component                     Weight
  --------------------------- --------
  Output score                     50%
  Strike-rate score                30%
  Opportunity-context score        20%

Each component is normalized against the maximum value in the selected
player cohort. The score is relative to that cohort, not an absolute
measure of batting ability.

### Day 3 decision

The possible case of a batting record with `batting_position=None` was
discussed and considered hypothetical for the current CricHeroes data.

**Decision:** Do not add special handling for missing batting positions
in V1. Retain the existing average-position-weight calculation using
`regular_opportunities` as the denominator.

Players who do not bat are already represented with zero batting
opportunities; they are not added to the innings batting list.

## 5. Frontend status

### Existing structure

``` text
frontend/
  src/
    app/
      layout/
      App.css
      App.tsx
      index.css
      main.tsx
    assets/
    features/
      chat/
      hooks/
      services/
      types/
      ChatPage.tsx
    shared/
      components/
      utils/
```

Frontend stack: React + TypeScript + Vite.

Reuse this structure where practical. Do not rebuild the frontend or
introduce a new architecture without a clear need.

### Day 4 --- In progress

-   [ ] Inspect existing `ChatPage.tsx`
-   [ ] Inspect `App.tsx` and application entry point
-   [ ] Inspect `package.json` and Vite configuration
-   [ ] Review existing chat components, hooks, services, and types
-   [ ] Identify the FastAPI question endpoint and request/response
    schema
-   [ ] Implement or complete the chat interface
-   [ ] Connect React to FastAPI
-   [ ] Display user questions and assistant answers
-   [ ] Add loading and error states
-   [ ] Run end-to-end tests with real cricket questions

**Immediate next step:** Inspect `frontend/src/features/ChatPage.tsx`,
`frontend/src/app/App.tsx`, `frontend/package.json`, and relevant files
under `frontend/src/features/chat`, `services`, and `types`. Confirm
actual paths from the project tree.

## 6. V1 completion checklist

-   [x] Scorecard data parsing and models
-   [x] Deterministic batting and bowling analytics
-   [x] Opportunity analytics
-   [x] Utilisation analytics
-   [x] LLM tool selection and execution
-   [ ] React chat experience
-   [ ] React-to-FastAPI integration
-   [ ] End-to-end validation of the complete user journey
-   [ ] V1 completion review

## 7. Scope control

Complete the agreed V1 workflow before adding new features. Player
winning impact, additional contribution metrics, role-aware scoring,
embeddings, and RAG are outside current V1 scope unless explicitly
agreed later.

## 8. Development and learning preferences

-   Make one change at a time.
-   Inspect existing code before proposing replacements.
-   Explain why a change is needed, not just what code to paste.
-   Prefer practical explanations and JavaScript/TypeScript comparisons.
-   Let the developer implement changes and review their work.
-   Avoid unnecessary refactoring, architecture changes, and feature
    creep.
-   Update this file when a milestone, decision, or meaningful task
    status changes.

## 9. Current status summary

**Backend:** Core V1 analytics and GenAI tool-calling workflow are
implemented.\
**Frontend:** React + TypeScript + Vite project exists; implementation
review and integration are pending.\
**Current focus:** Day 4 --- complete the React chat experience and
validate the full React → FastAPI → GenAI → Python analytics → React
flow.

## 10. Update log

  -----------------------------------------------------------------------
  Date                                Update
  ----------------------------------- -----------------------------------
  17 Dec 2026                         Created project status tracker.
                                      Backend V1 analytics and tool
                                      calling marked complete. Day 4
                                      frontend integration identified as
                                      the current phase.

  -----------------------------------------------------------------------
