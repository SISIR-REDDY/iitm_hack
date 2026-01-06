"""
DREAMER Dataset Loader
Loads and parses DREAMER.mat file containing EEG, ECG, and VAD ratings
"""

import numpy as np
import scipy.io as sio
from pathlib import Path
import pandas as pd

class DREAMERLoader:
    """
    DREAMER Dataset Structure:
    - 23 participants
    - 18 video stimuli per participant
    - 14 EEG channels (Emotiv EPOC headset)
    - 2 ECG channels
    - Sampling rate: 128 Hz for EEG, 256 Hz for ECG
    - Self-assessment ratings: Valence, Arousal, Dominance (1-5 scale)
    """
    
    def __init__(self, mat_file_path):
        """Load DREAMER.mat file"""
        self.mat_file_path = Path(mat_file_path)
        if not self.mat_file_path.exists():
            raise FileNotFoundError(f"DREAMER.mat not found at {mat_file_path}")
        
        print(f"Loading DREAMER dataset from {mat_file_path}...")
        self.data = sio.loadmat(str(mat_file_path), struct_as_record=False, squeeze_me=True)
        self.DREAMER = self.data['DREAMER']
        
        # EEG channel names (Emotiv EPOC 14 channels)
        self.eeg_channels = ['AF3', 'F7', 'F3', 'FC5', 'T7', 'P7', 'O1',
                             'O2', 'P8', 'T8', 'FC6', 'F4', 'F8', 'AF4']
        
        self.eeg_fs = 128  # EEG sampling rate
        self.ecg_fs = 256  # ECG sampling rate
        
        print(f"✓ Dataset loaded successfully")
        print(f"  Participants: {len(self.DREAMER.Data)}")
        print(f"  EEG channels: {len(self.eeg_channels)}")
        print(f"  EEG sampling rate: {self.eeg_fs} Hz")
    
    def get_all_vad_ratings(self):
        """
        Extract all VAD ratings across all participants and stimuli
        
        Returns:
            DataFrame with columns: [participant_id, stimulus_id, valence, arousal, dominance]
        """
        all_ratings = []
        
        for subj_idx, subject_data in enumerate(self.DREAMER.Data, 1):
            # subject_data.ScoreValence, ScoreArousal, ScoreDominance
            # Shape: (n_stimuli,) - ratings for each video
            
            n_stimuli = len(subject_data.ScoreValence)
            
            for stim_idx in range(n_stimuli):
                all_ratings.append({
                    'participant_id': subj_idx,
                    'stimulus_id': stim_idx + 1,
                    'valence': subject_data.ScoreValence[stim_idx],
                    'arousal': subject_data.ScoreArousal[stim_idx],
                    'dominance': subject_data.ScoreDominance[stim_idx]
                })
        
        ratings_df = pd.DataFrame(all_ratings)
        
        print(f"\nVAD Ratings Summary:")
        print(f"  Total samples: {len(ratings_df)}")
        print(f"  Valence range: [{ratings_df['valence'].min():.1f}, {ratings_df['valence'].max():.1f}]")
        print(f"  Arousal range: [{ratings_df['arousal'].min():.1f}, {ratings_df['arousal'].max():.1f}]")
        print(f"  Dominance range: [{ratings_df['dominance'].min():.1f}, {ratings_df['dominance'].max():.1f}]")
        
        return ratings_df
    
    def get_eeg_data(self, participant_id, stimulus_id):
        """
        Get EEG data for specific participant and stimulus
        
        Args:
            participant_id: 1-indexed participant ID (1-23)
            stimulus_id: 1-indexed stimulus ID (1-18)
        
        Returns:
            eeg_data: numpy array (channels x time)
            baseline: numpy array (channels x time) - first 61 seconds
            stimulus: numpy array (channels x time) - remaining time
        """
        subject_data = self.DREAMER.Data[participant_id - 1]
        
        # EEG data is in subject_data.EEG.stimuli
        # Shape: (n_channels, n_samples)
        eeg_trial = subject_data.EEG.stimuli[stimulus_id - 1]
        
        # DREAMER protocol: 61 seconds baseline + stimulus duration
        baseline_duration = 61  # seconds
        baseline_samples = baseline_duration * self.eeg_fs
        
        baseline = eeg_trial[:, :baseline_samples]
        stimulus = eeg_trial[:, baseline_samples:]
        
        return eeg_trial, baseline, stimulus
    
    def get_ecg_data(self, participant_id, stimulus_id):
        """
        Get ECG data for specific participant and stimulus
        
        Returns:
            ecg_data: numpy array (2 channels x time)
        """
        subject_data = self.DREAMER.Data[participant_id - 1]
        ecg_trial = subject_data.ECG.stimuli[stimulus_id - 1]
        return ecg_trial
    
    def export_for_matlab(self, output_dir):
        """
        Export EEG data in format ready for MATLAB preprocessing
        
        Saves one .mat file per participant containing all trials
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True, parents=True)
        
        print(f"\nExporting data for MATLAB preprocessing...")
        
        for subj_idx, subject_data in enumerate(self.DREAMER.Data, 1):
            # Collect all EEG trials for this subject
            n_stimuli = len(subject_data.EEG.stimuli)
            
            # Get dimensions from first trial
            first_trial = subject_data.EEG.stimuli[0]
            n_channels, n_samples = first_trial.shape
            
            # Stack all trials: (channels, time, trials)
            eeg_all_trials = np.zeros((n_channels, n_samples, n_stimuli))
            
            for stim_idx in range(n_stimuli):
                eeg_all_trials[:, :, stim_idx] = subject_data.EEG.stimuli[stim_idx]
            
            # Save for MATLAB
            output_file = output_dir / f'subject{subj_idx:02d}_raw.mat'
            sio.savemat(
                str(output_file),
                {
                    'eeg_data': eeg_all_trials,
                    'channel_labels': self.eeg_channels,
                    'sampling_rate': self.eeg_fs,
                    'participant_id': subj_idx
                },
                do_compression=True
            )
            
            print(f"  ✓ Subject {subj_idx:02d}: {eeg_all_trials.shape} -> {output_file.name}")
        
        print(f"\n✓ All data exported to {output_dir}")
    
    def save_labels_csv(self, output_file):
        """Save VAD labels as CSV for Phase 1 and Phase 4"""
        ratings_df = self.get_all_vad_ratings()
        ratings_df.to_csv(output_file, index=False)
        print(f"\n✓ Labels saved to {output_file}")
        return ratings_df


def main():
    """Test loader and export data"""
    # Load DREAMER dataset
    loader = DREAMERLoader('DREAMER.mat')
    
    # Get all VAD ratings
    ratings_df = loader.get_all_vad_ratings()
    
    # Save labels for Python scripts
    loader.save_labels_csv('Data/RAW_3D_DATASET/labels.csv')
    
    # Export for MATLAB preprocessing
    loader.export_for_matlab('Data/RAW_3D_DATASET')
    
    # Test: Load one trial
    print("\nTesting data loading...")
    eeg_trial, baseline, stimulus = loader.get_eeg_data(1, 1)
    print(f"  EEG trial shape: {eeg_trial.shape}")
    print(f"  Baseline shape: {baseline.shape}")
    print(f"  Stimulus shape: {stimulus.shape}")
    
    print("\n" + "="*60)
    print("DREAMER DATA PREPARATION COMPLETE")
    print("="*60)
    print("Next steps:")
    print("1. Run Phase 1: python phase1_exploratory/exploratory_analysis.py")
    print("2. Run Phase 2: MATLAB preprocessing scripts")


if __name__ == "__main__":
    main()
