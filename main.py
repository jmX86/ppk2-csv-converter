import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.pyplot import axes
from pandas import DataFrame


def calculate_averages_in_chunks(df, chunk_size=100, first_zero=True):
    # Identify the second column by index (index 1)
    first_col = df.columns[0]
    target_col = df.columns[1]
    print("Second column is:", target_col)

    result_list = []
    if first_zero:
        result_list.append({first_col: 0.00, target_col: 0.00})
    average_sum = 0
    average_ts = 0
    average_num = 0

    for row in df.itertuples():
        if row[0] == 0:
            # print("pass")
            continue
        average_sum = average_sum + row[2]
        average_ts = average_ts + row[1]
        average_num = average_num + 1
        if average_num == chunk_size:
            result_list.append(
                {first_col: (average_ts / average_num) / 1000, target_col: (average_sum / average_num) / 1000})
            average_sum = 0
            average_ts = 0
            average_num = 0

    # 4. Save to a new CSV
    # Converting the series back to a DataFrame for a clean output format
    result_df = pd.DataFrame(result_list)

    return result_df


def transform_data_reduce(df, chunk_size, first_zero=True):
    print("Original Data:")
    print(df.head())

    # 2. Perform transformations
    # Example 1: Rename columns
    # df = df.rename(columns={'old_name': 'new_name'})

    # Example 2: Convert a numeric column (e.g., doubling values)
    # if 'price' in df.columns:
    #     df['price'] = df['price'] * 2

    # Example 3: Convert text to uppercase
    # if 'category' in df.columns:
    #     df['category'] = df['category'].str.upper()

    # 3. Save to a new CSV
    # index=False prevents pandas from writing row numbers to the file
    result_df = calculate_averages_in_chunks(df, chunk_size=chunk_size, first_zero=first_zero)

    return result_df

def move_timestamp(dataFrame):
    df = dataFrame.copy()
    offset = 0
    result_list = []
    first_col = df.columns[0]
    target_col = df.columns[1]

    for row in df.itertuples():
        if row[0] == 0:
            offset = row[1]

        result_list.append(
            {first_col: row[1] - offset,
             target_col: row[2]}
        )

    result_df = pd.DataFrame(result_list)

    return result_df

def div_column_by(dataFrame, col_index, divisor):
    df = dataFrame.copy()
    result_list = []
    first_col = df.columns[0]
    target_col = df.columns[col_index]

    for row in df.itertuples():
        result_list.append(
            {first_col: row[1],
             target_col: row[col_index+1]/divisor}
        )

    result_df = pd.DataFrame(result_list)

    return result_df

def extract_column(dataFrame, col_index):
    df = dataFrame.copy()
    result_list = []
    first_col = df.columns[0]
    target_col = df.columns[col_index]

    for row in df.itertuples():
        result_list.append(
            {first_col: row[1],
             target_col: row[col_index+1]}
        )

    result_df = pd.DataFrame(result_list)

    return result_df

def calculate_average(df, column):
    avg_sum = df.mean(axis=1)
    print("Sum:", avg_sum)
    avg_num = len(df)
    print("rows:", avg_num)

    return avg_sum / avg_num

def main():
    inputFolder = "./csv/"
    inputFile1 = "esp32-c5-rmt-sleep"
    inputFile2 = "esp32-s3-rmt-sleep"
    inputFile3 = "esp32-c5-rmt-nosleep"
    inputFile4 = "esp32-s3-rmt-nosleep"
    inputFile5 = "esp32-c5-gpt-sleep"
    inputFile6 = "esp32-s3-gpt-sleep"
    inputFile7 = "esp32-c5-gpt-nosleep"
    inputFile8 = "esp32-s3-gpt-nosleep"
    inputFile9 = "stm32-g4-gpt-nosleep"

    inputFile10 = "esp32-c5-rmt-seg-commission"
    inputFile11 = "esp32-s3-rmt-seg-commission"
    inputFile12 = "esp32-c5-gpt-seg-commission"
    inputFile13 = "esp32-s3-gpt-seg-commission"
    inputFile14 = "stm32-g4-gpt-seg-commission"

    inputFile15 = "esp32-c5-seg-sleep"
    inputFile16 = "esp32-s3-seg-sleep"

    inputFile17 = "esp32-c5-gpt-seg-query"
    inputFile18 = "esp32-s3-gpt-seg-query"
    inputFile19 = "esp32-c5-rmt-seg-query"
    inputFile20 = "esp32-s3-rmt-seg-query"
    inputFile21 = "stm32-g4-gpt-seg-query"

    labelC5 = "ESP32-C5"
    labelS3 = "ESP32-S3"
    labelG4 = "STM32G4"

    chunk_size = 600

    outputFile1 = inputFile1 + "-" + str(chunk_size) + "reduce.csv"
    outputFile2 = inputFile2 + "-" + str(chunk_size) + "reduce.csv"
    outputFile3 = inputFile3 + "-" + str(chunk_size) + "reduce.csv"
    outputFile4 = inputFile4 + "-" + str(chunk_size) + "reduce.csv"
    outputFile5 = inputFile5 + "-" + str(chunk_size) + "reduce.csv"
    outputFile6 = inputFile6 + "-" + str(chunk_size) + "reduce.csv"
    outputFile7 = inputFile7 + "-" + str(chunk_size) + "reduce.csv"
    outputFile8 = inputFile8 + "-" + str(chunk_size) + "reduce.csv"
    outputFile9 = inputFile9 + "-" + str(60) + "reduce.csv"
    outputFile10 = inputFile10 + "-" + str(1000) + "reduce.csv"
    outputFile11 = inputFile11 + "-" + str(1000) + "reduce.csv"
    outputFile12 = inputFile12 + "-" + str(1000) + "reduce.csv"
    outputFile13 = inputFile13 + "-" + str(1000) + "reduce.csv"
    outputFile14 = inputFile14 + "-" + str(100) + "reduce.csv"
    outputFile15 = inputFile15 + "-" + str(100) + "reduce.csv"
    outputFile16 = inputFile16 + "-" + str(100) + "reduce.csv"
    outputFile17 = inputFile17 + "-curr-mA.csv"
    outputFile18 = inputFile17 + "-comm.csv"
    outputFile19 = inputFile18 + "-curr-mA.csv"
    outputFile20 = inputFile18 + "-comm.csv"
    outputFile21 = inputFile19 + "-curr-mA.csv"
    outputFile22 = inputFile19 + "-comm.csv"
    outputFile23 = inputFile20 + "-curr-mA.csv"
    outputFile24 = inputFile20 + "-comm.csv"
    outputFile25 = inputFile21 + "-curr-mA.csv"
    outputFile26 = inputFile21 + "-comm.csv"

    inputFile = inputFile21
    outputFile = outputFile25

    # df = pd.read_csv(inputFolder + inputFile + ".csv")
    #
    # stats = df[df.columns[1]].agg(['min', 'mean', 'std', 'max'])
    # print(stats)
    # return

    # df = move_timestamp(df)
    #
    # #Save data to file
    # # df = transform_data_reduce(inputFolder + inputFile + ".csv", inputFolder + outputFile, chunk_size)
    # df = transform_data_reduce(df, chunk_size, first_zero=False)
    #
    # # df.to_csv(inputFolder + outputFile, float_format='%.1f', index=False)
    # df.to_csv(inputFolder + outputFile, index=False)
    # return

    # Extract column
    # df = extract_column(df, 3)
    # df.to_csv(inputFolder + outputFile, index=False)
    # return

    # Move timestamp to 0
    # df = move_timestamp(df)
    # df.to_csv(inputFolder + outputFile, index=False)
    # return

    # Divide column by
    # df = div_column_by(df, 1, 1000)
    # df.to_csv(inputFolder + outputFile, index=False)
    # return

    mergeFile1 = outputFile25
    mergeFile2 = outputFile26
    mergeFile3 = outputFile12
    mergeFile4 = outputFile13
    mergeFile5 = outputFile14

    mergeFileOutput = "stm32-g4-gpt-comm"
    # Read data from file
    df = pd.read_csv(inputFolder + mergeFile1)

    df2 = pd.read_csv(inputFolder + mergeFile2)
    df3 = pd.read_csv(inputFolder + mergeFile3)
    df4 = pd.read_csv(inputFolder + mergeFile4)
    df5 = pd.read_csv(inputFolder + mergeFile5)

    fig, ax = plt.subplots()
    # 2. Create a plot (e.g., a line plot)
    # sns.lineplot(data=df5, x=df5.columns[0], y=df5.columns[1], color='green', ax=ax, label=labelG4+" GPT")
    #
    # sns.lineplot(data=df3, x=df3.columns[0], y=df3.columns[1], color='cyan', ax=ax, label=labelC5+" GPT")
    # sns.lineplot(data=df4, x=df4.columns[0], y=df4.columns[1], color='orange', ax=ax, label=labelS3+" GPT")
    # sns.lineplot(data=df, x=df.columns[0], y=df.columns[1], color='blue', ax=ax, label=labelC5 + " RMT")
    # sns.lineplot(data=df2, x=df2.columns[0], y=df2.columns[1], color='red', ax=ax, label=labelS3 + " RMT")

    # Twin axis
    sns.lineplot(data=df, x=df.columns[0], y=df.columns[1], color='blue', ax=ax, label="I("+labelG4+")")
    ax2 = ax.twinx()
    sns.lineplot(data=df2, x=df2.columns[0], y=df2.columns[1], color='red', ax=ax2, label="DALI RX")
    lines1, labels1 = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()

    ax.legend(lines1+lines2, labels1+labels2, loc='upper left')
    ax2.legend().remove()

    # 3. Add titles or labels if needed
    plt.title(f'Podaci: {mergeFile1} i\n          {mergeFile2}', fontsize=8)
    # plt.title(f'Podaci: {mergeFile1} ,\n          {mergeFile2} ,\n          {mergeFile3}', fontsize=8)
    # plt.title(f'Podaci: {mergeFile1} ,\n          {mergeFile2} ,\n          {mergeFile3} ,\n          {mergeFile4}', fontsize=8)
    # plt.title(f'Podaci: {mergeFile1} ,{mergeFile2} ,\n          {mergeFile3} ,{mergeFile4} ,\n          {mergeFile5}', fontsize=8)

    ax.set_xlabel(r'Vrijeme [ms]')
    ax.set_ylabel(r'Struja [mA]')
    ax2.set_ylabel(r"DIGITAL")

    ax.set_ylim(25, 47.5)
    ax2.set_ylim(-2, 3)
    ax2.set_yticks([0, 1])
    # 4. Display the plot

    plt.savefig(f'{mergeFileOutput}.svg', bbox_inches='tight')
    plt.show()


# Run the script
if __name__ == "__main__":
    main()
