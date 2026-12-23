/**
 * Athena athletics coaching data absorbed from the visible Athena Project
 * Requirements ChatGPT conversation (Batches 24–25).
 *
 * Only explicitly present resources 234–243 and 245–254 are included.
 * Resource 244 was supplementary timer audio, not a drill. Batches outside the
 * visible chat chunk and the separate Calisthenics conversation are not invented.
 */
export type Discipline = "throws" | "hurdles";

export interface AthleticsDrill {
  id: number;
  title: string;
  discipline: Discipline;
  event: string;
  cues: string[];
  image: string;
  audio: string;
}

export const ATHLETICS_DRILLS: AthleticsDrill[] = [
  { id: 234, title: "Shot Put Grip and Neck Placement", discipline: "throws", event: "shot_put", cues: ["Rest the shot at the base of the fingers", "Press gently against the neck below the jaw", "Keep the wrist firm and elbow lifted"], image: "images/234_shot_put_grip_and_neck_placement.png", audio: "audio/234_shot_put_grip.wav" },
  { id: 235, title: "Shot Put Glide and Power Position", discipline: "throws", event: "shot_put", cues: ["Stay low during the glide", "Land balanced with hips ready to turn", "Keep the shot fixed at the neck"], image: "images/235_shot_put_glide_and_power_position.png", audio: "audio/235_shot_put_glide.wav" },
  { id: 236, title: "Shot Put Delivery and Reverse", discipline: "throws", event: "shot_put", cues: ["Drive through legs and hips", "Push upward and forward", "Recover under control inside the circle"], image: "images/236_shot_put_delivery_and_reverse.png", audio: "audio/236_shot_put_delivery.wav" },
  { id: 237, title: "Discus Grip and Standing Release", discipline: "throws", event: "discus", cues: ["Spread fingers across the discus", "Keep the thumb light and arm long", "Practise standing release before turns"], image: "images/237_discus_grip_and_standing_release.png", audio: "audio/237_discus_grip_release.wav" },
  { id: 238, title: "Discus Rotational Phases", discipline: "throws", event: "discus", cues: ["Move through entry, turn, power and release", "Keep the throwing arm long", "Finish balanced inside the circle"], image: "images/238_discus_rotational_phases.png", audio: "audio/238_discus_rotation.wav" },
  { id: 239, title: "Javelin Grip, Carry and Approach", discipline: "throws", event: "javelin", cues: ["Carry the javelin near head height", "Use smooth controlled approach steps", "Keep the point aligned with travel direction"], image: "images/239_javelin_grip_carry_and_approach.png", audio: "audio/239_javelin_approach.wav" },
  { id: 240, title: "Javelin Withdrawal, Crossovers and Impulse", discipline: "throws", event: "javelin", cues: ["Withdraw smoothly behind the head", "Use controlled crossover steps", "Arrive at the impulse step ready to block"], image: "images/240_javelin_withdrawal_crossover_impulse.png", audio: "audio/240_javelin_withdrawal.wav" },
  { id: 241, title: "Javelin Block, Release and Follow-Through", discipline: "throws", event: "javelin", cues: ["Plant the front foot with a firm front side", "Lead with the elbow over the shoulder", "Follow through without crossing the foul line"], image: "images/241_javelin_block_release_followthrough.png", audio: "audio/241_javelin_release.wav" },
  { id: 242, title: "Hammer Throw Grip, Winds and Turns", discipline: "throws", event: "hammer", cues: ["Hold the handle securely with arms long", "Build rhythm through slow winds", "Turn from feet and hips before release"], image: "images/242_hammer_throw_grip_winds_turns_release.png", audio: "audio/242_hammer_fundamentals.wav" },
  { id: 243, title: "Olympic Throw Errors and Sector Safety", discipline: "throws", event: "throws_safety", cues: ["Check the entire landing sector is clear", "Use suitable implements and supervision", "Stop for sharp pain, dizziness or instability"], image: "images/243_olympic_throw_errors_and_sector_safety.png", audio: "audio/243_olympic_throw_safety.wav" },
  { id: 245, title: "Hurdle Start and Approach", discipline: "hurdles", event: "sprint_hurdles", cues: ["Accelerate smoothly from the start", "Use a consistent step pattern to hurdle one", "Keep eyes forward and avoid stuttering"], image: "images/245_hurdle_start_and_approach.png", audio: "audio/245_hurdle_start_approach.wav" },
  { id: 246, title: "Hurdle Take-Off Distance and Attack", discipline: "hurdles", event: "sprint_hurdles", cues: ["Take off far enough to travel forward", "Drive the lead knee toward the hurdle", "Keep a slight forward body angle"], image: "images/246_hurdle_takeoff_distance_and_attack.png", audio: "audio/246_hurdle_takeoff.wav" },
  { id: 247, title: "Hurdle Lead-Leg Mechanics", discipline: "hurdles", event: "sprint_hurdles", cues: ["Lead with the knee before extending", "Keep toes pulled upward", "Snap the foot down beneath the body"], image: "images/247_hurdle_lead_leg_mechanics.png", audio: "audio/247_lead_leg.wav" },
  { id: 248, title: "Hurdle Trail-Leg Mechanics", discipline: "hurdles", event: "sprint_hurdles", cues: ["Open the hip and bring the knee forward", "Keep the heel close to the body", "Avoid twisting away from the lane"], image: "images/248_hurdle_trail_leg_mechanics.png", audio: "audio/248_trail_leg.wav" },
  { id: 249, title: "Hurdle Clearance Posture", discipline: "hurdles", event: "sprint_hurdles", cues: ["Lean from hips without collapsing the chest", "Keep head and eyes forward", "Minimise vertical rise"], image: "images/249_hurdle_clearance_posture.png", audio: "audio/249_clearance_posture.wav" },
  { id: 250, title: "Hurdle Landing and First Step", discipline: "hurdles", event: "sprint_hurdles", cues: ["Land close to centre of mass", "Keep landing knee softly bent", "Drive trail knee forward immediately"], image: "images/250_hurdle_landing_and_first_step.png", audio: "audio/250_landing_first_step.wav" },
  { id: 251, title: "Three-Step Hurdle Rhythm", discipline: "hurdles", event: "sprint_hurdles", cues: ["Run between hurdles rather than bounding", "Keep cadence quick and even", "Practise lower hurdles before race height"], image: "images/251_three_step_hurdle_rhythm.png", audio: "audio/251_three_step_rhythm.wav" },
  { id: 252, title: "Common Hurdling Errors", discipline: "hurdles", event: "sprint_hurdles", cues: ["Reduce hurdle height and speed", "Rebuild take-off distance and rhythm", "Practise lead and trail legs separately"], image: "images/252_common_hurdling_errors.png", audio: "audio/252_hurdling_errors.wav" },
  { id: 253, title: "Steeplechase Barrier Clearance", discipline: "hurdles", event: "steeplechase", cues: ["Approach under control with eyes forward", "Clear smoothly and regain rhythm", "Do not step on barriers unless trained"], image: "images/253_steeplechase_barrier_clearance.png", audio: "audio/253_steeplechase_barrier.wav" },
  { id: 254, title: "Steeplechase Water Jump and Safety", discipline: "hurdles", event: "steeplechase", cues: ["Learn dry barriers before water jump", "Use supervised facilities with known depth", "Land actively and stop for slipping or pain"], image: "images/254_steeplechase_water_jump_and_safety.png", audio: "audio/254_water_jump_safety.wav" },
];

export const ATHLETICS_SAFETY = [
  "Olympic throws, hurdles and steeplechase require suitable facilities and qualified supervision.",
  "Use age-, level- and event-appropriate implements and barrier heights.",
  "Throw or jump only when the landing area and lanes are fully clear.",
  "Progress speed, height, spacing and implement weight gradually.",
  "Stop for sharp pain, dizziness, instability, collision or unsafe surfaces.",
];

export const THROWS_TRACKING_FIELDS = ["event", "implement_weight", "throw_distance", "valid_or_foul", "release_angle", "attempt_number", "dominant_side", "RPE", "pain", "video_confidence"];
export const HURDLES_TRACKING_FIELDS = ["hurdle_height", "hurdle_spacing", "approach_steps", "takeoff_distance", "clearance_time", "landing_distance", "step_pattern", "lead_leg", "trail_leg", "RPE", "pain", "video_confidence"];
export const ADDITIONAL_AUDIO = [
  { id: 244, title: "Olympic Throw Station Timer Demo", file: "audio/244_olympic_throw_station_timer_demo.wav", kind: "timer" },
  { id: 255, title: "Hurdle Three-Step Rhythm Cue", file: "audio/255_hurdle_three_step_rhythm_cue.wav", kind: "rhythm_cue" },
];
