"""
CULMINATING ASSIGNMENT 3: Musical Note Detection

Create a program which detects the note being played from the given audio file based on its frequency.
It is up to you to employ an appropriate methodology to process the audio signal and detect the note.
The relevant data file is named "Guitar-note-1.wav" and is located in data > musical-notes.
In the same directory, we also provide a reference for the corresponding frequencies of each note.

Your code needs to be successful as well as sufficiently commented/documented to receive full credit.
We have provided a possible method for converting the .wav file to usable data below.
All file paths need to be relative and execute from this file's directory;
the Visual Studio Code setting "Python > Terminal: Execute in File Dir" 
must be enabled in File > Preferences > Settings.

See Canvas for additional requirements.
"""
### Setup ###
from scipy.io import wavfile
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import butter, find_peaks, sosfiltfilt

# Read WAV file (replace "None")
path =  "../../data/musical-notes/Guitar-note-1.wav"

notelist = pd.read_csv("../../data/musical-notes/note-frequencies-reference.csv", skiprows=2, header = None, names=["Note", "Frequency"])  # remove header

# Testing notelist output and data types
# print(notelist.head())  # Check the contents of the note list
# print(notelist.dtypes)  # Check the data types of the columns

def load_audio(path):
    """
    Load an audio file and return the sample rate and data.
    """
    sample_rate, data = wavfile.read(path)
    
    data = data.astype(float)  # Convert to float for processing

    time = np.arange(len(data)) / sample_rate  # Time axis for plotting
    
    return sample_rate, data, time

sample_rate, data, time = load_audio(path)

# Checking output of the read function
# print(sample_rate)
# print(data)
# print(time)



### Part 1: Plotting the Audio Signal ###

def plot_whole(time , data):
    
    """
    Plot the entire audio signal. 
    """

    plt.figure(figsize=(10, 4))
    plt.title('Audio Signal')
    plt.xlabel('Time(s)')
    plt.ylabel('Amplitude')
    plt.xlim(0 , time[-1])
    plt.plot(time, data)
    plt.grid(alpha=0.3)
    plt.legend(loc="upper right")
    plt.show()

    return



### Part 2: PLotting Filtered Signal ###


def spectrum(signal, sample_rate):
    """
    Compute the frequency spectrum of a signal
    """
    signal = signal - np.mean(signal)  # Remove offset
    n = len(signal)
    nfft = int(2 ** np.ceil(np.log2(n * 8)))  # Next power of 2 for zero-padding
    magnitude = np.abs(np.fft.fft(signal, n=nfft))  # FFT and magnitude
    freq_bins = np.fft.fftfreq(nfft, d=1/sample_rate)  # Frequency bins
   
    return freq_bins, magnitude


def fundamental_frequency(freq_bins, magnitude):
    """
    Fundamental frequency = lowest significant spectral peak.
    """
    keep = (freq_bins >= notelist["Frequency"].min() * 0.9) & (freq_bins <= notelist["Frequency"].max() * 1.1) # Keep only frequencies within the range of the note list
    f, m = freq_bins[keep], magnitude[keep] 
    peaks, _ = find_peaks(m, height = 0.10 * m.max()) # Finding peaks >= 10% of the highest
    
    return f[peaks[0]]


def plot_frequency(freq_bins, magnitude, f0):
    """
    Plot the frequency spectrum of the given signal.
    """
    # Plot the frequency spectrum
    plt.plot(freq_bins[:len(freq_bins)//2], magnitude[:len(magnitude)//2])
    plt.title('Wave Model Frequency')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.xlim(0 , 5 * f0)
    plt.axvline(x=f0, color='r', linestyle='--', label=f'Fundamental Frequency: {f0:.2f} Hz')
    plt.grid()
    plt.legend(loc="upper right")
    plt.show()

    return


def plot_filtered(time, data, sample_rate, f0, periods=5):
    """Band-pass filter around f0 and plot a few periods of original vs. filtered signal."""
    
    data = data - np.mean(data)  # Remove offset
    
    low, high = 0.8 * f0, min(1.2 * f0, 0.99 * sample_rate / 2)  # Band-pass range
    sos = butter(4, [low, high], btype='bandpass', fs=sample_rate, output='sos')  # Butterworth filter
    filtered = sosfiltfilt(sos, data)  # Apply filter

    start = int(np.argmax(np.abs(filtered)))  # Start at the loudest part of the note
    length = int(periods * sample_rate / f0)  # Length of the segment   
    seg = slice(start, start + length)  # Segment to plot

    plt.figure(figsize=(10, 4))
    plt.plot(time[seg], data[seg], label='Original (DC removed)')
    plt.plot(time[seg], filtered[seg], label='Filtered')
    plt.title('Filtered Signal')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()

    return



## Part 3: Determining the Note ###

def get_note_from_frequency(frequency):
    """
    Given a frequency, return the corresponding musical note.
    This function should map frequencies to notes based on standard tuning.
    """
    # Mapping frequencies to notes
    diff = np.abs(np.log2(notelist["Frequency"] / frequency)) # Calculate the difference in octaves
    idx = diff.idxmin()    # Find the index of the closest note
    row = notelist.loc[idx] # Get the corresponding row from the note list
    
    return row["Note"], row["Frequency"], # Return the note, its reference frequency, and the difference in cents


### Main ###

# P1
plot_whole(time , data)

#P2
freq_bins, magnitude = spectrum(data, sample_rate)

f0 = fundamental_frequency(freq_bins, magnitude)

plot_frequency(freq_bins, magnitude, f0)

plot_filtered(time, data, sample_rate, f0, periods=5)

#P3
final_note, final_frequency = get_note_from_frequency(f0)
print("The note played is:", final_note)
print("The reference frequency of this note is:", final_frequency, "Hz")
print ("The detected frequency is:", f0, "Hz")