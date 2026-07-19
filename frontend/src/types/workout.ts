export type WorkoutType = 'pushup' | 'squat';

export type WorkoutStage = 'up' | 'down' | 'unknown';

export interface PoseResponse {
  detected: boolean;
  count: number;
  stage: WorkoutStage;
  angle?: number;
}

export interface WorkoutSession {
  isActive: boolean;
  workoutType: WorkoutType;
  count: number;
  stage: WorkoutStage;
  startTime?: number;
}

export interface FrameData {
  base64: string;
  timestamp: number;
}