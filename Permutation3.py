def generate_permutations(nums):
  result = []
  generate_permutations_recursive(nums, 0, [], result)
  return result

def match(p1,p2):
  return p1[0] == p2[0] or p1[1] == p2[1]

def generate_permutations_recursive(nums, index, currentPermutation, result):
  if index == len(nums):
    result.append(currentPermutation)
  else:
    # create a new permutation by adding the current number at every position
    for i in range(len(currentPermutation)+1):
      newPermutation = list(currentPermutation)
      if i+1 < len(newPermutation):
        if match( newPermutation[i], nums[index] ) and match(nums[index], newPermutation[i+1]):
          newPermutation.insert(i, nums[index])
      else:
        if len(newPermutation)  == 0 or match( newPermutation[i], nums[index] ):
          newPermutation.insert(i, nums[index])
      generate_permutations_recursive(nums, index + 1, newPermutation, result)


def main():

  p = [1,5,6,7]
  p.insert(2, 9)
  print(p)
  cards2 =  [('H',3), ('H', 4), ("S", 4), ('D', 5), ('D', 1), ('D', 6), ('D', 7)] 

  print("Here are all the permutations: " + str(generate_permutations(cards2)))


main()