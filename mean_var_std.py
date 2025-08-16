import numpy as np

def calculate(list):
    """
    Calculates statistical measures (mean, variance, standard deviation, max, min, sum)
    across the rows, columns, and entire 3x3 matrix formed from a list of 9 numbers.

    Parameters:
        list (list of int/float): A list of exactly 9 numerical values.

    Returns:
        dict: A dictionary containing the computed statistics with the following structure:
            {
                'mean': [[col1, col2, col3], [row1, row2, row3], overall],
                'variance': [...],
                'standard deviation': [...],
                'max': [...],
                'min': [...],
                'sum': [...]
            }
    Raises:
        ValueError: If the input list does not contain exactly 9 elements.
    """
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    
    # Convert list to 3x3 NumPy matrix

    matrix = np.array(list).reshape(3, 3)

    # Compute statistics along columns (axis=0), rows (axis=1), and entire matrix

    calculations = {
        'mean': [
            [float(x) for x in np.mean(matrix, axis=0)],  # columns
            [float(x) for x in np.mean(matrix, axis=1)],  # rows
            float(np.mean(matrix))                        # overall
        ],
        'variance': [
            [float(x) for x in np.var(matrix, axis=0)],
            [float(x) for x in np.var(matrix, axis=1)],
            float(np.var(matrix))
        ],
        'standard deviation': [
            [float(x) for x in np.std(matrix, axis=0)],
            [float(x) for x in np.std(matrix, axis=1)],
            float(np.std(matrix))
        ],
        'max': [
            [int(x) for x in np.max(matrix, axis=0)],
            [int(x) for x in np.max(matrix, axis=1)],
            int(np.max(matrix))
        ],
        'min': [
            [int(x) for x in np.min(matrix, axis=0)],
            [int(x) for x in np.min(matrix, axis=1)],
            int(np.min(matrix))
        ],
        'sum': [
            [int(x) for x in np.sum(matrix, axis=0)],
            [int(x) for x in np.sum(matrix, axis=1)],
            int(np.sum(matrix))
        ]
    }

    return calculations