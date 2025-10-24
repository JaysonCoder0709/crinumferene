def calculate_rectangle_perimeter(length, width):
  return 2 * (length + width)
def calculate_square_perimeter(side):
  return 4 * side
def main():
  shape_type = input("Enter 'rectangle' or 'square': ").lower()
  if shape_type == 'rectangle':
    try:
      length = float(input("Enter the length of the rectangle: "))
      width = float(input("Enter the width of the rectangle: "))
      if length <= 0 or width <= 0:
        print("Length and width must be positive values.")
      else:
        perimeter = calculate_rectangle_perimeter(length, width)
        print(f"The perimeter of the rectangle is: {perimeter}")
    except ValueError:
      print("Invalid input. Please enter numeric values for length and width.")
  elif shape_type == 'square':
    try:
      side = float(input("Enter the side length of the square: "))
      if side <= 0:
        print("Side length must be a positive value.")
      else:
        perimeter = calculate_square_perimeter(side)
        print(f"The perimeter of the square is: {perimeter}")
    except ValueError:
      print("Invalid input. Please enter a numeric value for the side length.")
  else:
    print("Invalid shape type. Please enter 'rectangle' or 'square'.")
if __name__ == "__main__":
  main()