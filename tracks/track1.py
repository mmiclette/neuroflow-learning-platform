# tracks/track1.py
# Track 1 — AI Fundamentals
# 3 lessons, Foundation level, no API calls.

import streamlit as st
from utils.quiz import render_quiz
from utils.session import complete_lesson, is_lesson_complete


# ---------------------------------------------------------------------------
# Lesson content
# ---------------------------------------------------------------------------

LESSONS = {
    1: {
        "concept": """
Artificial intelligence is a broad term for computer systems that perform tasks that would
otherwise require human judgment. The word "AI" gets applied to everything from a spam filter
to a diagnostic imaging system to Claude, which creates confusion about what any given AI
system can actually do. The clearest way to cut through that confusion is to understand five
major types, in order from most concrete to most specific.

**Symbolic AI** is the oldest and most intuitive form. A symbolic AI system follows explicit
rules that a human wrote. If this condition is true, do that. There is no learning. The
system only does exactly what its rules specify, nothing more.

NeuroFlow uses symbolic AI today. The logic that determines which content a patient receives,
which assessment to deliver next, and when to trigger a clinical alert is rule-based. A
clinician or product team defined those rules and the system executes them. This makes
symbolic AI predictable and auditable; you can always trace an output back to the rule
that produced it. The limitation is brittleness: if a situation arises that no rule covers,
the system cannot adapt.

Rules must match exactly to be triggered, and this is the core weakness of symbolic AI.
A patient who describes their symptoms as "feeling empty" or "like I'm going through the
motions" would not trigger a rule written for "depressed" or "hopeless," even though both
phrases carry real clinical weight. The rule cannot infer meaning; it can only match what
it was explicitly written to match.

**Statistical machine learning** takes a different approach. Instead of following rules, an
ML model learns from examples. A developer provides a large dataset of past cases with known
outcomes, and the model identifies statistical patterns that connect inputs to those outcomes.
When it encounters a new case, it applies those learned patterns to generate a prediction.

BHIQ uses statistical ML. NeuroFlow builds each BHIQ model from that client's own data, such as
claims, assessment scores, and diagnosis codes, paired with known outcomes. The model learns which
combinations of factors are statistically associated with higher risk in that population. There is
no single BHIQ model shared across clients.

**Deep learning** is a type of machine learning that uses neural networks: computational
structures with many processing layers that can learn highly complex patterns. Medical imaging
analysis, such as detecting abnormalities in radiology scans, is a deep learning application.
Deep learning is also the foundation that large language models are built on.

**Generative AI** is AI that creates new content rather than classifying inputs or predicting
outcomes. The content it produces can be text, images, video, audio, or code, depending on
what the model was trained on. Midjourney generates images. Veo generates video. These are all
generative AI systems. Generative AI is a broader category: large language models are one
type of generative AI, but not all generative AI systems are language models.

**Large language models (LLMs)** are a specific type of generative AI trained on text. They
understand language, follow instructions, reason through problems, and generate fluent written
output. Claude, GPT-5, Gemini, and Llama are all LLMs. Claude is an LLM, which is a specific
kind of generative AI trained on text. Other generative AI systems work with different
modalities. Midjourney produces images. Veo produces video. The category label describes what the
model generates, not how capable it is.

This distinction matters for NeuroFlow staff when explaining what Claude can and cannot do
(Claude is an LLM and cannot generate images or video natively), and when discussing AI with
technically literate partners, where conflating these terms signals imprecision.

Across all five types, human oversight remains essential. An ML model's risk score informs
a clinical decision; it does not make it. An LLM's drafted policy brief requires review before
submission. The role of human judgment shifts from generating the analysis to reviewing,
interpreting, and acting on AI outputs.

**AI Use Cases in NeuroFlow Products**

| Capability | AI Type | Description |
|---|---|---|
| Individual Trigger Logic | Symbolic AI | When a patient completes an assessment, receives a tag, or meets a defined threshold, the platform routes the appropriate next action. This includes follow-up assessments, content modules, and clinical alerts. The sequencing and selection of what a patient receives follows the same rule-based logic. Every output traces back to a rule that produced it. |
| Program Automation | Symbolic AI | An event-driven system that listens for EHR triggers including scheduling, admission, and discharge events, then executes pre-configured workflows in response. The rules driving each action are defined by care program design, not learned from data. |
| NeuroFlow Severity Score | Symbolic AI | Uses clinician-defined rules to evaluate risk factors and assign weighted increments to a cumulative score. No weights are learned from data. The model produces the same output for the same inputs every time, making it fully traceable and auditable. |
| Journal Entry Risk Detection | NLP (rule-based) | Matches words and phrases in patient text entries that are associated with suicide risk or self-harm, and raises an alert for a person to review. It does not diagnose the patient or assess their level of risk. Because it matches defined language, it can miss phrasing that no rule covers. |
| BHIQ Predictive Models | Statistical ML | Models built from each client's own data. They address questions such as which members may have an undiagnosed condition, who is at higher risk, who is likely to engage in care, how providers perform, and how much network capacity is needed. |
| SmartMatch: provider matching | Symbolic AI and statistical ML | Rules first narrow the list to providers who fit the patient's preferences, insurance, and availability. A machine learning model then ranks those providers. Send partner questions about how the model works to Data Science. |
| SmartMatch: chat for care managers | Generative AI (an LLM with retrieval) | A care manager asks a question in plain language, such as which providers fit a member's needs. The tool looks up relevant information first, then uses it to write the answer. This method is called retrieval-augmented generation, or RAG. Care managers use it. Patients do not. The care manager checks the answer and makes the choice. |
""",
        "quiz": [
            {
                "question": (
                    "NeuroFlow's logic for determining which assessment to deliver to a "
                    "patient is based on criteria a clinical team defined: if PHQ-9 score "
                    "exceeds a threshold, trigger the next step. No data training was involved. "
                    "Which type of AI does this describe?"
                ),
                "options": [
                    "Statistical machine learning",
                    "Deep learning",
                    "Symbolic / rule-based AI",
                    "Generative AI",
                ],
                "correct_index": 2,
                "hint": "Think about whether this system learned from data or follows rules a human wrote.",
            },
            {
                "question": (
                    "BHIQ's risk stratification model was trained on historical patient data "
                    "with known outcomes. When a new patient's data is entered, it generates "
                    "a risk score. Which type of AI does this describe?"
                ),
                "options": [
                    "Symbolic AI: it follows rules a clinician wrote",
                    "Generative AI: it produces new content based on patterns in its training data",
                    "Statistical machine learning: it learned patterns from labeled data",
                    "Large language model: it processes language to generate responses",
                ],
                "correct_index": 2,
                "hint": "BHIQ generates a prediction by applying patterns learned from historical data.",
            },
        ],
    },
    2: {
        "concept": """
Machine learning is the AI paradigm most directly relevant to NeuroFlow's analytics products.
Understanding how these models work, what they learn from, and where they fail makes staff more
effective when explaining BHIQ to health system and payer audiences.

**How machine learning works**

An ML model learns from examples. A developer does not write rules that say "if X then Y."
They provide the model with a large dataset of inputs paired with known outcomes, and the model
identifies statistical patterns connecting the two. Once trained, the model applies those patterns
to new inputs it has never seen to generate predictions.

**Three core ML approaches**

**Supervised learning** trains on labeled data: historical cases where the correct outcome is
already known. A behavioral health risk model is trained on thousands of patient records where
the actual outcome (hospitalization, deterioration, disengagement) is documented. The model
learns which input combinations are associated with which outcomes. BHIQ uses supervised learning.

**Unsupervised learning** trains on unlabeled data to find natural structure. A population
segmentation model might cluster patients into groups based on behavioral health patterns without
being told in advance what the groups should be.

**Reinforcement learning** trains a model through feedback, rewarding desired behaviors and
penalizing undesired ones. This is how many AI systems that play games or optimize processes
are trained.

**Where supervised ML models fail:** these apply specifically to supervised learning. Understanding them helps staff set appropriate expectations with partners.

**Overfitting** occurs when a model learns the training data too well. It memorizes specific
examples rather than general patterns, and performs poorly on new data.

**Distribution shift** occurs when the population the model is deployed on differs
meaningfully from the population it was trained on. A risk model trained on commercial
insurance claims may underperform when applied to a Medicaid population with different
care patterns, documentation practices, and social determinants of health.

**Data poisoning** involves adversarial manipulation of training data. Less common in
healthcare ML but relevant for any system where data inputs are not tightly controlled.

**Explainability gaps** occur when a model's reasoning cannot be traced back to
interpretable factors. This creates challenges for clinical adoption; "the model said so"
is not sufficient justification for a clinical decision.

NeuroFlow's position spans both symbolic AI (rule-based logic in the platform) and
statistical ML (BHIQ risk stratification). Being able to describe the difference accurately
is a meaningful differentiator in health system and federal partner conversations.
""",
        "quiz": [
            {
                "question": (
                    "Another vendor trained its risk model on data from a large commercial insurer. "
                    "A health system deploys it with a Medicaid population, and the model's accuracy "
                    "is lower than expected. (BHIQ avoids this by building from each client's own data.) "
                    "What ML failure mode does this describe?"
                ),
                "options": [
                    "Overfitting: the model memorized training data",
                    "Data poisoning: someone altered the training data",
                    "Explainability failure: the model's reasoning cannot be traced by the care team",
                    "Distribution shift: the model is being used on a different population",
                ],
                "correct_index": 3,
                "hint": "Think about whether the deployment population matches the training population.",
            },
            {
                "question": (
                    "What is the key distinction between how a symbolic AI system and a "
                    "statistical ML model arrive at an output?"
                ),
                "options": [
                    "Symbolic AI follows rules a person wrote; ML finds patterns in past data",
                    "Symbolic AI is more accurate; ML is faster",
                    "ML systems always require more data than symbolic systems to function",
                    "Symbolic AI can only be used for simple tasks; ML is required for complex ones",
                ],
                "correct_index": 0,
                "hint": "One system uses human-defined rules; the other learns patterns from data.",
            },
        ],
    },
    3: {
        "concept": """
NeuroFlow uses four types of AI, and understanding which is which prevents the most common
confusion staff encounter in partner and customer conversations:

- **Symbolic AI:** the rule-based logic in the platform that controls assessment delivery and clinical alerts
- **Statistical ML:** the BHIQ risk models, each built from one client's own data
- **NLP:** rules that flag specific words and phrases in patient text entries that are associated with suicide risk or self-harm
- **LLMs:** Claude Teams for internal work, and generative AI in some product tools for staff, such as the SmartMatch chat for care managers. For product details, ask Data Science

Each type has different capabilities, different failure modes, and different appropriate uses.
This lesson covers the fourth type (large language models) and how they emerged from the
broader field of natural language processing.

**The evolution of NLP**

Early NLP systems were rule-based. To detect depression in a clinical note, a developer might
define rules such as: if the note contains "depressed," "hopeless," or "PHQ-9," flag it. These
systems were brittle; any phrasing outside predefined patterns, such as "feeling empty" or
"going through the motions," would be missed despite being clinically meaningful.

Statistical NLP improved on this by learning patterns from labeled data rather than relying on
hand-coded rules. These models captured broader linguistic patterns, though they still often
relied on surface-level representations of text.

Modern transformer-based models build contextual representations of language, where meaning
depends on surrounding words. This allows them to generalize across varied phrasing, handle
longer inputs, and perform a wide range of language tasks with greater flexibility.

That said, users can still attempt to evade detection. On platforms like Reddit, some use
euphemisms such as "sewer slide" in place of "suicide." While this can bypass simpler systems,
more advanced models increasingly account for such variations.

Unlike earlier rule-based systems that relied on hand-coded linguistic patterns, or
statistical models that treated words as isolated counts, transformers build contextual
representations of meaning, so the same word carries different weight depending on everything
around it. At sufficient scale, these models gain capabilities that earlier approaches could
not: understanding long documents, generating coherent multi-paragraph text, following complex
instructions, and reasoning across domains.

**NLP, LLMs, and small language models**

These three terms describe related but distinct technologies. Understanding the differences
explains why Claude behaves so differently from the AI already embedded in EHR systems and
screening tools.

| | Traditional NLP | Large language models (LLMs) | Small language models (SLMs) |
|---|---|---|---|
| **How it works** | Hand-coded rules or statistical pattern matching on text | Transformer neural network trained on massive general corpora | Transformer architecture, smaller parameter count, often fine-tuned on domain-specific data |
| **Examples** | EHR symptom extractors, ICD code mappers, clinical text parsers | Claude, GPT, Gemini | Phi-3, Mistral 7B, BioMedLM |
| **Strengths** | Fast, predictable, explainable, low cost | General reasoning, instruction following, long context, generation | Fast inference, lower cost, deployable on-premise, fine-tunable for specific domains |
| **Limitations** | Brittle; breaks on unfamiliar phrasing; no generation capability | High compute cost, cloud dependency, general rather than specialized | Less capable on open-ended tasks; requires fine-tuning investment for best results |
| **When to use** | Narrow, repetitive extraction tasks at scale where precision matters more than flexibility | Open-ended reasoning, drafting, analysis, research, instruction-following | Fast, specific, domain-constrained tasks where cloud dependency or cost is a constraint |

The symptom detection diagram above shows traditional NLP at work: rules and lexicons mapping
clinical phrases to standardized codes. It is fast and reliable for that narrow task, but it
cannot explain a regulatory change, draft a BD brief, or reason across multiple documents.
That is the domain where LLMs like Claude operate.

SLMs are worth knowing because they represent the direction healthcare AI is heading for
embedded, real-time, or PHI-sensitive applications where cloud dependency is a constraint.

**What NLP is used for in healthcare**

**Clinical documentation:** extracting structured information from unstructured clinical
notes. Identifying diagnoses, medications, symptoms, and risk factors from free text clinicians
write rather than structured fields they fill in.

**Measurement and screening:** processing patient-reported text to identify clinical signals
that structured assessments might miss.

**Prior authorization and coding:** automating identification of relevant diagnosis codes
and clinical justifications from documentation.

The constant across all AI types: **human oversight remains essential.** A risk score informs
a clinical decision; it does not make it. A drafted policy brief requires review before
submission. The role of human judgment does not disappear with AI; it shifts.
""",
        "quiz": [
            {
                "question": (
                    "A health system partner asks whether BHIQ uses 'the same kind of AI "
                    "as Claude.' What is the most accurate response?"
                ),
                "options": [
                    "Yes: all modern AI products use the same underlying technology",
                    "No: BHIQ is a statistical model that scores risk, and Claude is a language model that generates text. They suit different uses",
                    "Yes: both products use neural networks trained on clinical text, so they work the same way and can be evaluated with the same methods",
                    "No: BHIQ does not use AI, it uses analytics",
                ],
                "correct_index": 1,
                "hint": "Think about whether BHIQ and Claude were trained on the same kind of data for the same kind of task.",
            },
            {
                "question": (
                    "A clinical director says 'I don't want a computer making decisions "
                    "about my patients.' What is the most accurate and constructive response?"
                ),
                "options": [
                    "AI models are more accurate than clinicians so the concern is misplaced",
                    "The concern only applies to generative AI, not to predictive models like BHIQ",
                    "BHIQ only acts on high-confidence scores, and a clinician can review the rest of its decisions afterward",
                    "That is the right concern to raise. BHIQ's score identifies patients who are statistically more likely to deteriorate, and it informs your judgment. The decision about what to do stays with you",
                ],
                "correct_index": 3,
                "hint": "What does the risk model actually produce, and who makes the final decision?",
            },
        ],
    },
    4: {
        "concept": """
<iframe width="100%" height="380" src="https://www.youtube.com/embed/7vg9fRX7yKk" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen style="border-radius:6px; display:block; margin:16px 0;"></iframe>

Behavioral health partners, federal program officers, and health system due diligence teams now ask governance questions in almost every serious conversation about NeuroFlow's AI. These questions are becoming more common. In 2026, states enacted 44 health AI laws across 24 states, according to Manatt Health. Clinical AI in behavioral health drew the most attention.

This lesson gives you enough literacy to engage these questions credibly for 2-3 minutes, route the conversation to the right team before committing NeuroFlow to a written position, and recognize when a partner's question signals a governance concern you need to flag internally. The goal is not regulatory expertise. It is the ability to hold the room while you get the right people involved.

**The categorical distinction**

Regulators treat clinical AI differently depending on what the AI does, who it talks to, and how much clinician judgment sits between the AI's output and the patient. Five categories matter.

**Clinical decision support** presents information and recommendations to a licensed clinician who reviews them and makes the final decision. The clinician can see the logic, can override it, and is accountable for the decision. BHIQ and the alerts for suicide risk language are designed to fall here.

**Autonomous clinical AI** takes action without clinician review. This is the category FDA regulates most heavily. NeuroFlow does not build or deploy autonomous clinical AI.

**Patient-facing AI agents** interact with patients directly rather than through a clinician in a therapeutic capacity. Therapeutic chatbots and autonomous symptom triage tools fall here. The NeuroFlow solution does not include AI therapy or AI chatbots for patients. Always say "for patients."

**Staff-facing AI tools** help our own teams or a client's staff do their work, such as finding information or options. Some of these tools use generative AI. **Do not tell a partner that NeuroFlow has no generative AI in its products.**

**Clinician-designed patient engagement** is the category partners most often conflate with patient-facing AI agents. NeuroFlow's journeys, automated assessment delivery, and content sequencing all sit here. These tools deliver clinician-approved content to patients on schedules and in sequences that licensed clinicians design and own. The AI executes the protocol. The clinician built it. This is not autonomous AI, and it is not a patient-facing AI agent. This category uses two distinct compliance mechanisms, covered in detail below.

Establishing the right category early in a conversation is the single most useful skill for speaking to governance questions. A partner asking "how do you handle AI safety?" is asking a different question depending on whether they think NeuroFlow builds chatbots, CDS, or clinician-designed engagement tools.

**Two federal frameworks worth knowing by name**

The **21st Century Cures Act** created a category called **non-device clinical decision support**. Software can fall outside FDA's device rules when it supports a licensed clinician who can review the reasoning and make the decision independently. FDA updated its guidance on this category in January 2026. NeuroFlow designs its AI products to stay within this boundary.

Two details matter in conversation. FDA looks more closely at software that calls for an immediate clinical response, and at software that gives recommendations to patients instead of clinicians. If a partner raises either one, route the question to legal.

**HTI-1 and HTI-5** cover certified health IT, such as electronic health records. HTI-1, a 2024 rule, required certified systems to show information about predictive AI tools. That information is often called a **model card**. **HTI-5 removed the model card and risk management requirements, effective December 28, 2026.**

Partners may still ask for model information as part of their own due diligence. Do not tell them that HTI-1 requires it, and do not tell them that they no longer need it. Route the request to Contracting, which can share documents under an NDA. Data Science answers questions about how a model works.

**Federal and state law together.** A December 2025 executive order directs federal agencies to challenge some state AI laws. Congress has not passed a law that overrides them. State laws still apply unless a court or Congress says otherwise.

**The state law landscape**

State laws differ, and new ones took effect throughout 2026. Learn the five categories so you can recognize the question. Do not try to memorize each law.

| Category | Examples | What the laws address |
|---|---|---|
| **AI in therapy and mental health care** | Illinois HB 1806, Nevada AB 406, Colorado HB 26-1195, Maine LD 2082, Rhode Island H 7349, Vermont H 816, Tennessee SB 1580 | AI that delivers therapy or presents itself as a clinician. Several also limit how licensed clinicians use AI. |
| **Clinical decision support** | California AB 1979, California SB 503 | Keeping clinical judgment with a licensed professional, and finding and reducing bias in tools that inform care. Both take effect January 1, 2027. |
| **Disclosure and automated decisions** | Texas SB 1188, Texas TRAIGA, California AB 3030, California AB 489, Colorado SB 26-189 | Telling patients when AI is used, not implying that AI is licensed, and giving notice when technology influences important decisions. |
| **Consumer chatbots** | Utah HB 452, California SB 243, New York S-3008C, Washington HB 2225, Oregon SB 1546 | Chatbots that talk directly with users, including disclosure and crisis response. |
| **Health plan use of AI** | Arizona, Connecticut, Maryland, Nebraska, Texas | AI used to deny coverage, often with a requirement for human review. |

**What to know about the therapy laws**

These laws are the closest to our work, so read them carefully.

- **They are not all the same.** Tennessee's law focuses on AI that claims to be a mental health professional. Illinois and Nevada go further and limit what clinicians can do with AI.
- **Support tasks are treated differently from care.** Several laws allow AI for administrative or supporting tasks and hold the clinician responsible for the result.
- **Treatment recommendations get extra attention.** Some states require a licensed professional to review and approve them. Others are stricter.
- **Some laws limit AI that detects emotions or mental states.** Send any question about risk detection to legal.
- **Recording a session often requires written consent.**

The NeuroFlow solution does not include AI therapy or AI chatbots for patients. That answers part of the question. Whether a specific product fits a specific state's law is a legal question, and legal answers it.

**California's laws on clinical decision support**

California signed two laws on September 30, 2026. Both take effect January 1, 2027. Know them by name, because they define clinical decision support broadly. The definition includes AI that produces a prediction, classification, or recommendation that informs care.

- **AB 1979 protects clinical judgment.** Health facilities, clinics, and physicians must take reasonable steps to make sure a licensed professional uses independent judgment when AI informs care. They also cannot use AI to do work that requires a license, or to direct unlicensed staff in doing that work.
- **SB 503 addresses bias.** Developers must make reasonable efforts to find and reduce the risk of biased results. For tools with a known or foreseeable risk of bias, they must also give documentation on uses, risks, training data, and performance to the facilities, clinics, and practices that use them. Those organizations must monitor the tools for bias.

A California partner may ask for bias testing results or model documentation. Do not say whether a law applies to a NeuroFlow product. Send that question to legal, and send the document request to Contracting.

**Colorado changed its broader AI law**

Colorado repealed SB 24-205 before it took effect. SB 26-189 takes its place, with an effective date of January 1, 2027. A court case has paused enforcement for now. It focuses on notice and consumer rights when automated technology influences important decisions. Many HIPAA covered entities and business associates are exempt from most of its duties, with conditions. If a partner mentions "the Colorado AI Act," ask which law they mean, and route the details to legal.

**Patient engagement and the two compliance mechanisms**

Patient engagement tools are the category most likely to generate confusion in state-law conversations. Terms like "automated," "journeys," and "engagement" can sound like autonomous AI to a legal reviewer unfamiliar with how the platform works. Staff should be able to distinguish two different mechanisms on the NeuroFlow platform, each with its own compliance rationale.

**Automated assessment delivery.** Sending a validated instrument like the PHQ-9 or GAD-7 is not AI-generated material. It is scheduling and routing infrastructure for validated clinical measurement. Clinicians design the rules that determine when and which assessments a patient receives. Some assessments fire on a schedule. Others trigger based on prior results, such as a longer diagnostic instrument following a positive screening. In both cases, the material being delivered was authored and validated by the broader clinical research community, not generated by AI. The platform delivers it. The clinician designs the logic.

**Content sequencing with pre-authored materials.** Journeys and similar engagement pathways deliver pre-authored educational and supportive content on clinician-designed logic. The content itself was reviewed and approved at the time of authorship. The protocol determines when each piece fires, to whom, and under what conditions.

When a partner raises concerns about "automated AI" reaching patients, establish which mechanism they are actually asking about. Assessment delivery is measurement infrastructure. Content sequencing is pre-reviewed content on clinician-designed logic. Neither is autonomous AI.

**The five questions partners ask most often**

| Question | What you can say |
|---|---|
| **Is your AI FDA-regulated?** | Our clinical tools are designed to operate as non-device clinical decision support under the 21st Century Cures Act. They give information to a licensed clinician, who can review the basis for it. Legal can confirm how that applies to a specific product. |
| **Does your AI make clinical decisions?** | No. Our clinical tools inform a licensed clinician, who keeps full authority over the decision. |
| **Does your AI talk with patients?** | Our solution does not include AI therapy or AI chatbots for patients. Patients do receive automated messages, such as assessments like the PHQ-9, educational content written in advance, and crisis resources. Rules decide when those are sent. |
| **Can you deploy legally in our state given the new AI laws?** | Our clinical tools support licensed clinicians, who make the decisions. Our solution does not include AI therapy or AI chatbots for patients. State laws differ and are changing quickly, so our legal team reviews specific products and states. I can connect them with yours. |
| **Do you use generative AI?** | I want to give you a current and accurate answer for the product you are considering, so let me bring in our Contracting team. |

**Answer first, then hand off**

Use these answers in conversation. They let you say what is true about NeuroFlow without promising anything.

**When to hand off**

You can always give the answers above. Bring in another team when the partner needs more than that.

| The partner asks about | Send it to |
|---|---|
| Patient safety, including suicide risk detection and response | Clinical leadership |
| An AI review, a questionnaire, contract terms, documents under an NDA, generative AI, or adding another company's chat tool | Contracting |
| Whether NeuroFlow or a product complies with a law or regulation | Legal |
| A security control, certification, or infrastructure detail | Head of Information Security |
| How a model works, its training data, or its performance | Data Science |

Always send questions about suicide risk to clinical leadership. Also hand off when a partner will rely on your answer for their own compliance. For anything not in the table, start with Contracting.

Give the general answer, name what you cannot confirm, and offer the connection. For example:

> *"Our clinical tools support licensed clinicians, and they make the decisions. Our solution does not include AI therapy or AI chatbots for patients. I can't confirm how your state's law applies to the product you are considering, so I'd like to connect you with our legal team. I'll send the introduction after this call and follow up with you on timing."*

You can send an email to make the introduction. Do not answer the question in it. Do not state a position on FDA, HTI-1, HTI-5, or state law beyond the answers in the table.

The rate of change in clinical AI governance means specific rules, deadlines, and enforcement priorities shift frequently. The underlying skill, recognizing a governance question, speaking to it at a literate level, and routing it correctly, is stable.
""",
        "quiz": [
            {
                "question": (
                    "A health system CIO asks during a BD call: \"We're getting pressure "
                    "from our legal team about the new state AI laws. Can we still deploy "
                    "NeuroFlow in Illinois and Texas?\"\n\n"
                    "Which response reflects the most accurate framing?"
                ),
                "options": [
                    "I can't comment on state AI laws. Someone from our regulatory team will get back to you.",
                    "Our clinical tools support licensed clinicians, and those clinicians make the decisions. Our solution does not include AI therapy or AI chatbots for patients. I can't confirm how Illinois and Texas law apply to the products you are considering, so I'd like to connect you with our legal team. I'll send the introduction after this call.",
                    "Yes, and here is the framework. NeuroFlow is exempt from those state AI laws because our headquarters is in Pennsylvania. States can only regulate business enterprises in states in which those organizations are headquartered. I can send your legal team's review on this and connect you with our regulatory team if they want to discuss our exemption in these states.",
                    "Yes. Every state AI law targets chatbots or AI that acts without a clinician, and NeuroFlow does neither. You can tell your legal team that we are compliant in both states.",
                ],
                "correct_index": 1,
                "hint": (
                    "Staff should be able to hold this conversation for two to three "
                    "minutes before routing. Lead with the facts you know, say what legal "
                    "needs to confirm, and offer the connection."
                ),
                "option_hints": {
                    0: (
                        "This hands off without saying anything useful. Staff should be able to hold this "
                        "conversation for two to three minutes before routing. A "
                        "clear, accurate answer first keeps the partner's trust."
                    ),
                    2: (
                        "State AI laws regulate conduct affecting state residents, not "
                        "the company's headquarters location. This framing is factually "
                        "wrong and the partner's legal team will catch it."
                    ),
                    3: (
                        "This promises compliance in two states, which only legal can do. "
                        "It is also inaccurate. Some state laws, including Illinois, limit "
                        "how licensed clinicians use AI, not only chatbots."
                    ),
                },
            },
            {
                "question": (
                    "A partner sends an email with the following line: \"Please complete "
                    "the attached AI due diligence questionnaire and return it by Friday. "
                    "We plan to use your responses as part of our internal risk "
                    "assessment.\"\n\n"
                    "What is the correct next step?"
                ),
                "options": [
                    "Complete the questionnaire using the talking points from the lesson. They are designed to cover the most common governance questions.",
                    "Decline to respond. Due diligence questionnaires create legal exposure that NeuroFlow does not accept from partners.",
                    "Route it to Contracting before responding, because the partner will rely on written answers",
                    "Respond in writing with a high-level summary and offer to connect the partner with NeuroFlow's regulatory team for follow-up questions.",
                ],
                "correct_index": 2,
                "hint": (
                    "The lesson lists specific signals that mean a conversation has "
                    "crossed into formal positioning. Which signals are present in this "
                    "email?"
                ),
                "option_hints": {
                    0: (
                        "The talking points are for verbal partner conversations, not "
                        "written compliance attestations. Once a framing moves into "
                        "writing, it goes through Contracting first."
                    ),
                    1: (
                        "NeuroFlow does respond to due diligence questionnaires through "
                        "Contracting. Refusing to engage damages the partner "
                        "relationship. Route up instead of refusing."
                    ),
                    3: (
                        "A written summary, even at a high level, still commits NeuroFlow "
                        "to a position the partner can reference in their risk "
                        "assessment. Route first, then let Contracting manage "
                        "what goes in writing."
                    ),
                },
            },
        ],
    },
}


# ---------------------------------------------------------------------------
# Render function
# ---------------------------------------------------------------------------

def render_lesson(lesson_id: int) -> bool:
    """
    Render Track 1 lesson content. Returns True when the lesson is complete.
    """
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        st.error(f"Lesson 1.{lesson_id} not found.")
        return False

    track_id = 1

    # Already complete: still show content, skip quiz
    already_done = is_lesson_complete(track_id, lesson_id)

    # Split out inline <iframe> and <img> tags so they render as HTML rather
    # than being shown as raw markup.
    concept = lesson["concept"]
    if "<iframe " in concept or "<img " in concept:
        import re
        parts = re.split(
            r'(<iframe\b[^>]*>.*?</iframe>|<img\b[^>]*/?>)',
            concept,
            flags=re.DOTALL,
        )
        for part in parts:
            if not part.strip():
                continue
            stripped = part.lstrip()
            if stripped.startswith("<iframe ") or stripped.startswith("<img "):
                st.markdown(part, unsafe_allow_html=True)
            else:
                st.markdown(part)
    else:
        st.markdown(concept)

    st.markdown("---")

    # Quiz
    if already_done:
        st.success("✓  Lesson complete")
        return True

    quiz_passed = render_quiz(
        track_id=track_id,
        lesson_id=lesson_id,
        questions=lesson["quiz"],
        label="Concept check",
    )

    return quiz_passed
