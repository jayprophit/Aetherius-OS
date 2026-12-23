"""AI model-type and learning-paradigm catalogue (registry + local mechanisms).

This is a structured catalogue, NOT claims that each model or paradigm is trained
or running locally. Status is explicit per entry. Ambiguous owner-supplied terms
are recorded as SPEC_REQUIRED rather than invented.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class RegistryError(ValueError):
    pass


@dataclass(frozen=True)
class ModelType:
    id: str
    name: str
    family: str
    description: str
    status: str = "catalog_only"  # catalog_only | simulated_mechanism | spec_required
    learning: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class LearningParadigm:
    id: str
    name: str
    description: str
    status: str = "catalog_only"


MODEL_TYPES: tuple[ModelType, ...] = (
    ModelType("narrow_ai", "Narrow AI", "scope", "Task-specialised AI for one bounded domain; implemented baselines are task contracts only.", "simulated_mechanism", ("supervised", "reinforcement")),
    ModelType("general_ai", "General AI (AGI)", "scope", "Hypothetical broad human-level general capability; not implemented or claimed.", "spec_required"),
    ModelType("superintelligence", "Superintelligence", "scope", "Hypothetical beyond-human general intelligence; research/aspirational only.", "spec_required"),
    ModelType("symbolic_ai", "Symbolic / GOFAI", "symbolic", "Rules, logic, planners and knowledge representation.", "catalog_only"),
    ModelType("expert_system", "Expert System", "symbolic", "Domain rule base with inference engine and explanation.", "catalog_only"),
    ModelType("rule_based", "Rule-Based System", "symbolic", "Deterministic condition-action rules; local baselines use deterministic rules.", "simulated_mechanism"),
    ModelType("classical_ml", "Classical Machine Learning", "statistical", "Feature-engineered supervised/unsupervised statistical models.", "catalog_only"),
    ModelType("bayesian", "Bayesian / Probabilistic AI", "statistical", "Explicit probability models, belief updating and uncertainty.", "catalog_only"),
    ModelType("causal_ai", "Causal AI", "statistical", "Structural causal models, interventions and counterfactuals.", "catalog_only"),
    ModelType("ann", "Artificial Neural Network", "neural", "Layered parameterised networks trained by gradient methods.", "catalog_only"),
    ModelType("cnn", "Convolutional Neural Network", "neural", "Convolutional vision/spatial feature networks.", "catalog_only"),
    ModelType("rnn_lstm", "Recurrent / LSTM Network", "neural", "Sequential state networks for time series and sequences.", "catalog_only"),
    ModelType("transformer", "Transformer / LLM", "neural", "Attention-based sequence models and large language models.", "catalog_only"),
    ModelType("slm", "Small Language Model", "neural", "Compact on-device language models; no trained weights included.", "catalog_only"),
    ModelType("moe", "Mixture of Experts", "neural", "Sparse routing across specialised expert subnetworks.", "catalog_only"),
    ModelType("ssm", "State Space Model", "neural", "Recurrent/continuous-state sequence models (e.g. Mamba-like).", "catalog_only"),
    ModelType("multimodal", "Multimodal Foundation Model", "generative", "Joint text/image/audio/video understanding and generation.", "catalog_only"),
    ModelType("diffusion", "Diffusion Model", "generative", "Denoising generative models for images/audio/video/actions.", "catalog_only"),
    ModelType("gan", "Generative Adversarial Network", "generative", "Generator-discriminator adversarial training.", "catalog_only"),
    ModelType("vae", "Variational Autoencoder", "generative", "Latent-variable generative model with variational inference.", "catalog_only"),
    ModelType("autoregressive", "Autoregressive Generator", "generative", "Next-token/sample sequence generation; baseline text is template-based only.", "catalog_only"),
    ModelType("tts", "Text-to-Speech / Audio Generator", "generative", "Synthesised speech/audio; baseline outputs deterministic WAV tones, not speech.", "simulated_mechanism"),
    ModelType("asr", "Speech Recognition", "perception", "Audio-to-text recognition; contract only locally.", "catalog_only"),
    ModelType("image_gen", "Image Generation", "generative", "Pixel/symbolic image synthesis; local baseline writes valid deterministic PNG.", "simulated_mechanism"),
    ModelType("video_gen", "Video Generation", "generative", "Temporal visual synthesis; local baseline writes valid tiny animated GIF.", "simulated_mechanism"),
    ModelType("music_gen", "Music Generation", "generative", "Symbolic/audio music generation; local baseline writes deterministic WAV melody.", "simulated_mechanism"),
    ModelType("cad_gen", "AI-Assisted CAD", "generative", "Parametric CAD/geometry assistance; local baseline outputs valid DXF/STL text.", "simulated_mechanism"),
    ModelType("embedding", "Embedding / Retrieval Model", "retrieval", "Dense/code embeddings used by RAG; local hybrid memory uses feature hashing.", "simulated_mechanism"),
    ModelType("rag", "Retrieval-Augmented Generation", "retrieval", "Retrieve evidence before generating; local retrieval substrate exists, generation baseline only.", "catalog_only"),
    ModelType("gnn", "Graph Neural Network", "graph", "Message passing over graph-structured data.", "catalog_only"),
    ModelType("knowledge_graph", "Knowledge Graph AI", "graph", "Entities/relations with logical and graph reasoning.", "catalog_only"),
    ModelType("world_model", "World Model", "agentic", "Learned predictive model of environment dynamics; local world_sim is simulation only.", "simulated_mechanism"),
    ModelType("rl_agent", "Reinforcement Learning Agent", "agentic", "Policy/value learning from reward interaction.", "catalog_only"),
    ModelType("agentic_ai", "Agentic AI", "agentic", "Planned tool-using autonomous agents with approval gates.", "simulated_mechanism"),
    ModelType("multi_agent", "Collective / Multi-Agent AI", "agentic", "Coordination, delegation and communication across agents.", "simulated_mechanism"),
    ModelType("neuro_symbolic", "Neuro-Symbolic AI", "hybrid", "Neural perception/learning combined with symbolic rules/planning.", "catalog_only"),
    ModelType("active_inference", "Active Inference", "hybrid", "Free-energy / prediction-error minimisation agents.", "catalog_only"),
    ModelType("predictive_coding", "Predictive Coding", "hybrid", "Hierarchical prediction-error learning.", "catalog_only"),
    ModelType("evolutionary", "Evolutionary / Genetic AI", "bio_inspired", "Population-based selection, mutation and crossover.", "catalog_only"),
    ModelType("swarm", "Swarm Intelligence", "bio_inspired", "Decentralised stigmergic/collective optimisation.", "catalog_only"),
    ModelType("neuromorphic", "Neuromorphic AI", "bio_inspired", "Event-driven asynchronous spiking hardware/models.", "catalog_only"),
    ModelType("snn", "Spiking Neural Network", "bio_inspired", "Temporal spike-based neural computation.", "catalog_only"),
    ModelType("liquid_network", "Liquid Neural Network", "bio_inspired", "Continuous-time adaptive recurrent networks.", "catalog_only"),
    ModelType("quantum_ai", "Quantum AI / Quantum ML", "quantum", "Quantum circuits/annealers for learning or optimisation; no quantum hardware/run locally.", "spec_required"),
    ModelType("hybrid_quantum_classical", "Hybrid Quantum-Classical AI", "quantum", "Variational quantum circuits with classical optimisers; simulation/contract only.", "spec_required"),
    ModelType("federated_model", "Federated AI", "distributed", "Train across devices without central raw-data collection; contracts only locally.", "catalog_only"),
    ModelType("edge_ai", "Edge / Tiny AI", "distributed", "On-device constrained inference (low-bit/quantised); ternary/binary primitives exist locally.", "simulated_mechanism"),
    ModelType("lowbit_ai", "Low-Bit / Ternary AI", "distributed", "1-bit/ternary/4-bit quantisation-aware models such as BitNet-style research.", "simulated_mechanism"),
    ModelType("continual_ai", "Continual / Lifelong AI", "adaptive", "Online learning with catastrophic-forgetting controls and memory replay.", "catalog_only"),
    ModelType("meta_ai", "Meta-Learning AI", "adaptive", "Learning-to-learn / few-shot adaptation; catalog only.", "catalog_only"),
    ModelType("active_learning_ai", "Active-Learning AI", "adaptive", "Selects uncertain samples for labelling; metacognition helpers exist locally.", "simulated_mechanism"),
    ModelType("robotics_ai", "Embodied / Robotics AI", "embodied", "Perception-action loops for embodied systems; actuation remains owner-gated.", "spec_required"),
    ModelType("speech_ai", "Speech / Conversational AI", "perception", "Speech interfaces and dialogue; no production speech engine locally.", "catalog_only"),
    ModelType("vision_ai", "Vision AI", "perception", "Image/video understanding and detection; no trained vision weights locally.", "catalog_only"),
    ModelType("recommender_ai", "Recommender System", "decision", "Preference/ranking models with privacy and consent constraints.", "catalog_only"),
    ModelType("time_series_ai", "Time-Series Forecasting", "decision", "Sequential forecasting/risk models.", "catalog_only"),
    ModelType("ai_os", "AI Operating System", "systems", "Kernel/scheduler/memory/tooling substrate for AI agents; local simulations only.", "simulated_mechanism"),
)

LEARNING_PARADIGMS: tuple[LearningParadigm, ...] = (
    LearningParadigm("supervised", "Supervised Learning", "Learn from labelled input-output pairs."),
    LearningParadigm("unsupervised", "Unsupervised Learning", "Find structure/clusters/patterns without labels."),
    LearningParadigm("self_supervised", "Self-Supervised Learning", "Generate supervision from the data itself (masked/next-token)."),
    LearningParadigm("semi_supervised", "Semi-Supervised Learning", "Combine small labelled and larger unlabelled data."),
    LearningParadigm("reinforcement", "Reinforcement Learning", "Learn policies from reward/penalty interaction."),
    LearningParadigm("inverse_rl", "Inverse Reinforcement Learning", "Infer reward functions from demonstrated behaviour."),
    LearningParadigm("imitation", "Imitation / Behaviour Cloning", "Learn by copying demonstrations."),
    LearningParadigm("self_play", "Self-Play", "Improve through games/competition against copies of self."),
    LearningParadigm("active", "Active Learning", "Query most informative/uncertain examples."),
    LearningParadigm("online", "Online Learning", "Update incrementally from streaming data."),
    LearningParadigm("continual", "Continual / Lifelong Learning", "Learn tasks sequentially while limiting forgetting."),
    LearningParadigm("transfer", "Transfer Learning", "Reuse knowledge from a source task to a target task."),
    LearningParadigm("multi_task", "Multi-Task Learning", "Jointly learn related tasks with shared representation."),
    LearningParadigm("meta", "Meta-Learning", "Learn learning algorithms/initialisations for fast adaptation."),
    LearningParadigm("few_shot", "Few-Shot Learning", "Adapt from very few examples."),
    LearningParadigm("zero_shot", "Zero-Shot Learning", "Generalise to unseen tasks/classes without target examples."),
    LearningParadigm("in_context", "In-Context Learning", "Condition on prompt examples without weight updates."),
    LearningParadigm("federated", "Federated Learning", "Aggregate updates across decentralised clients; no raw central storage."),
    LearningParadigm("distributed", "Distributed / Parallel Learning", "Data/model/pipeline parallel training across nodes."),
    LearningParadigm("curriculum", "Curriculum Learning", "Order training examples by increasing difficulty."),
    LearningParadigm("contrastive", "Contrastive Learning", "Pull positives together and push negatives apart."),
    LearningParadigm("adversarial", "Adversarial Learning", "Train against adversarial examples/generators."),
    LearningParadigm("evolutionary", "Evolutionary Learning", "Population selection/mutation/crossover."),
    LearningParadigm("population_based", "Population-Based Training", "Evolve hyperparameters alongside weights."),
    LearningParadigm("hebbian", "Hebbian Learning", "Strengthen co-active connections."),
    LearningParadigm("spike_timing", "Spike-Timing-Dependent Plasticity", "Synaptic update based on relative spike timing."),
    LearningParadigm("bayesian_update", "Bayesian Updating", "Update posterior beliefs from evidence."),
    LearningParadigm("variational", "Variational Inference", "Optimise approximate posterior distributions."),
    LearningParadigm("em", "Expectation-Maximisation", "Alternate latent assignment and parameter updates."),
    LearningParadigm("ensemble", "Ensemble Learning", "Combine multiple models for robustness."),
    LearningParadigm("boosting", "Boosting", "Sequentially correct residual errors."),
    LearningParadigm("bagging", "Bagging", "Bootstrap-aggregate variance reduction."),
    LearningParadigm("knowledge_distillation", "Knowledge Distillation", "Train smaller student from teacher outputs."),
    LearningParadigm("quantization_aware", "Quantisation-Aware Training", "Train with low-bit simulated quantisation (STE primitives exist locally).", "simulated_mechanism"),
    LearningParadigm("peft_lora", "Parameter-Efficient / LoRA", "Adapt with small low-rank or adapter modules."),
    LearningParadigm("rlhf", "RLHF / RLAIF / DPO", "Align behaviour from human/AI feedback preferences."),
    LearningParadigm("retrieval_augmented", "Retrieval-Augmented Learning", "Ground answers in retrieved evidence."),
    LearningParadigm("world_model_learning", "World-Model Learning", "Learn latent dynamics for planning; local world_sim is simulation only.", "simulated_mechanism"),
    LearningParadigm("predictive_coding_learning", "Predictive Coding Learning", "Minimise hierarchical prediction errors."),
    LearningParadigm("active_inference_learning", "Active Inference Learning", "Minimise expected free energy through perception/action."),
    LearningParadigm("causal_learning", "Causal / Structural Learning", "Discover causal structure and effects."),
    LearningParadigm("quantum_variational", "Quantum Variational Learning", "Hybrid quantum-classical parameterised circuits; spec/hardware required.", "spec_required"),
    LearningParadigm("neuromorphic_learning", "Neuromorphic On-Chip Learning", "Event-driven local plasticity on neuromorphic hardware; spec/hardware required.", "spec_required"),
)

# Owner-supplied terms that are ambiguous; do not invent definitions.
AMBIGUOUS_OWNER_TERMS: dict[str, dict[str, str]] = {
    "vial learning": {"status": "SPEC_REQUIRED", "note": "Owner term supplied as 'vial learning'; meaning not provided. Candidate meanings not assumed."},
    "no content learning": {"status": "SPEC_REQUIRED", "note": "Owner term supplied as 'no content learning'; meaning not provided (possibly no-context/empty-content learning, but not assumed)."},
}


def model_types() -> dict[str, ModelType]:
    return {m.id: m for m in MODEL_TYPES}


def learning_paradigms() -> dict[str, LearningParadigm]:
    return {p.id: p for p in LEARNING_PARADIGMS}


def get_model_type(model_id: str) -> ModelType:
    try:
        return model_types()[model_id]
    except KeyError:
        raise RegistryError("unknown model type: " + model_id) from None


def get_paradigm(paradigm_id: str) -> LearningParadigm:
    try:
        return learning_paradigms()[paradigm_id]
    except KeyError:
        raise RegistryError("unknown learning paradigm: " + paradigm_id) from None


def validate_registry() -> dict[str, Any]:
    mids = [m.id for m in MODEL_TYPES]
    pids = [p.id for p in LEARNING_PARADIGMS]
    problems: list[str] = []
    if len(mids) != len(set(mids)):
        problems.append("duplicate model type id")
    if len(pids) != len(set(pids)):
        problems.append("duplicate learning paradigm id")
    known = set(pids)
    for m in MODEL_TYPES:
        if not m.id.strip() or not m.name.strip() or not m.description.strip():
            problems.append("empty model field: " + m.id)
        for p in m.learning:
            if p not in known:
                problems.append(f"{m.id} references unknown learning {p}")
    for p in LEARNING_PARADIGMS:
        if not p.id.strip() or not p.name.strip() or not p.description.strip():
            problems.append("empty paradigm field: " + p.id)
    if problems:
        raise RegistryError("; ".join(problems))
    return {"model_types": len(MODEL_TYPES), "learning_paradigms": len(LEARNING_PARADIGMS),
            "ambiguous_owner_terms": len(AMBIGUOUS_OWNER_TERMS), "problems": []}


def coverage_summary() -> dict[str, Any]:
    by_family: dict[str, int] = {}
    by_status: dict[str, int] = {}
    for m in MODEL_TYPES:
        by_family[m.family] = by_family.get(m.family, 0) + 1
        by_status[m.status] = by_status.get(m.status, 0) + 1
    return {"model_types": len(MODEL_TYPES), "learning_paradigms": len(LEARNING_PARADIGMS),
            "by_family": dict(sorted(by_family.items())), "by_status": dict(sorted(by_status.items())),
            "ambiguous_owner_terms": AMBIGUOUS_OWNER_TERMS}


__all__ = ["RegistryError", "ModelType", "LearningParadigm", "MODEL_TYPES", "LEARNING_PARADIGMS",
           "AMBIGUOUS_OWNER_TERMS", "model_types", "learning_paradigms", "get_model_type", "get_paradigm",
           "validate_registry", "coverage_summary"]
