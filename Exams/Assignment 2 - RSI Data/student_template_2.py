"""
CULMINATING ASSIGNMENT 2: RSI

Create a program which will provide answers to the tasks posed in the assignment description.

For this assignment, you will start from scratch with this blank template.
It is your reponsibility to include all necessary program components in this file.
Your code needs to be successful as well as sufficiently commented/documented to receive full credit.

The relevant data file is named "all_participant_data_rsi.csv" and is located in data > drop-jump.

All file paths need to be relative and execute from this file's directory;
the Visual Studio Code setting "Python > Terminal: Execute in File Dir" 
must be enabled in File > Preferences > Settings.

See Canvas for additional requirements.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats


### Part 1 ###


# Import file path
path = '../../data/drop-jump/all_participant_data_rsi.csv'

# Load file and pull data columns
def load_data(path, column1, column2):

    # Notify if file is not found
    try:
        df = pd.read_csv(path)
    except:
        print('***Could not open file***')

    # Seperating the force plate and accelerometer data
    force = df[column1]
    accel = df[column2]

    return df, force, accel

df, force, accel = load_data(path, 'force_plate_rsi', 'accelerometer_rsi')


# T-Test function
def ttest(forces, accel):

    null_hyp = []   # Placeholder for null hypothesis result

    #Stating the null hypothesis
    print('H0: the mean difference between force plate and accelerometer RSI is 0')
    print('H1: the mean difference is not 0')

    # Conducting ttest
    (result, p_value) = stats.ttest_rel(forces, accel)

    # Printing results
    print('T Value:', result, 'P Value:', p_value)

    # Varrify Null Hypothesis
    if p_value < 0.05:
        null_hyp.append('Null Hypothesis Rejected')  
    else:
        null_hyp.append('Null Hypothesis Failed to Reject')
    print(null_hyp)

    return null_hyp, result

ttest(force, accel)  # Run the T-test 


### Task 2 ###


# Funtion to find the chi squared and p-value
def find_chi2(data, length):

    mu, sigma = stats.norm.fit(data)    # Getting mean and standard deviation


    k = max(4, min(10, length // 5))    # Setting number of bins in intervals of 5

    edges = stats.norm.ppf(np.linspace(0, 1, k + 1), mu, sigma) # Setting the edges of the frame

    # Determining observed and expected values for chi squared
    observed, _ = np.histogram(data, bins = edges)
    expected = np.full(k, length / k)

    # Using the found observe and expected in the chi squared function
    chi_stat, p_chi = stats.chisquare(observed, expected, ddof = 2)
    
    print('Chi Squared:', chi_stat)
    print('P Value:', p_chi)

    #Determining the fit
    if p_chi > 0.05:
        print('Good Fit')
    else:
        print('Bad Fit')

    return chi_stat, p_chi, mu, sigma

chi_stat, p_chi, mu, sigma = find_chi2(accel, len(accel))

#Normal Curve Histogram function
def plot_histogram(data, mu, sigma):
    
    plt.hist(data, bins=10, density=True, edgecolor='black')
    x = np.linspace(data.min(), data.max(), 200)
    plt.plot(x,stats.norm.pdf(x, mu, sigma), "r-",)
    plt.xlabel("RSI")
    plt.ylabel("Density")
    plt.title("Acelerometer RSI with Normal Fit")
    plt.show()
   
    return

plot_histogram(accel, mu, sigma)


### Task 3 ###


print() #spacer

# Taking the csv and isolating the rows that contain only data on participant F
def Isolate_trial(df, trial_name, column1, column2):

    # Isolate the F_Trial rows in the dataset
    F_data = df[df['trial'].str.contains(trial_name)]   

    # Seperating the the force plate and accelerometer data 
    F_force = F_data[column1]
    F_accel = F_data[column2]
    
    # Test to see if it recognises rows
    print(F_data)
    # print(F_force)
    # print(F_accel)

    return F_data, F_force, F_accel

# Putting the Participant F data in the function
F_data, F_force, F_accel = Isolate_trial(df, 'F_trial','force_plate_rsi', 'accelerometer_rsi')

# Getting the Confidence interval
print() # Adding a gap

confidence = 0.95   # setting the percent confidence

def confidence_interval(data, confidence):
   
    n = len(data)
    mean = data.mean()
    sem = stats.sem(data)  # standard error of the mean

    # Finding the lower an dupper bounds of the CI
    lower, upper = stats.t.interval(confidence, df=n - 1, loc=mean, scale=sem)

    return mean, lower, upper

# Inputing the columns into the function to be found and printed to three decimal places
for col in ['force_plate_rsi', 'accelerometer_rsi']:
    mean, lower, upper = confidence_interval(F_data[col], confidence)
    print(col, 'Mean = ', round(mean, 3), '95% CI = ', round(lower, 3), 'to', round(upper, 3))