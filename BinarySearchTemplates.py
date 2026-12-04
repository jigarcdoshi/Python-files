print("Hello world")
#template 1
def binarysearch1(nums, target):
    l = 0 
    r = len(nums)-1
    while l <= r:
        mid = (l+r)//2
        print("l=", nums[l], "r=",  nums[r])
        print("processing mid=", nums[mid])
        if nums[mid] == target:
            return mid 
        elif (nums[mid] < target):
            l = mid+1 
        else:
            r = mid-1
    print(nums[:mid])
    print(nums[mid+1:])
    print(l,r)
    return False

print(binarysearch1([0,1,2,3,4,5,6,7,8,9], 5.5))
# print(binarysearch1([0,1,2,3,4,5,6,7,8,9], 11))
print("=======================================")
# template2 
def binarysearch2(nums, target):
    l = 0 
    r = len(nums)
    while l < r:
        mid = (l+r)//2
        print("l=", l, "r=", r)
        print("processing mid=", nums[mid])
        if (nums[mid] < target):
            l=mid+1
        else:
            r= mid
        
    print(l, r)
    return nums[l] == target
    

print(binarysearch2([0,1,2,3,4,5,6,7,8,9], 6))


print("=======================================")
#template 3
def binarysearch3(nums, target):
    l = 0 
    r = len(nums)-1
    if target < nums[0]:
        print(0)
        return 0
    if target > nums[-1]:
        print(len(nums))
        return len(nums)
    while l+1 < r:
        mid = (l+r)//2
        print("l=", l, "r=",  r)
        print("processing mid=", nums[mid])
        if nums[mid] == target:
            while nums[mid]==target:
                mid+=1 
            return mid
        if nums[mid]<target:
            l = mid
        else:
            r = mid
    print(l, r)
    return (l,r)

print(binarysearch3([0,1,2,2,2,3,3,4,4,5,5,5,5,5,5,5,5,6,7,8,9], 5.5))
print(binarysearch3([0,1,2,2,2,3,3,4,4,5,5,5,5,5,5,5,5,6,7,8,9], 8))
print(binarysearch3([0,1,2,2,2,3,3,4,4,5,5,5,5,5,5,5,5,6,7,8,9], -1))
# binarysearch2([0,1,2,3,4,5,6,7,8,9], 5)



def runningMedian(arr):
    # Write your code here
    print(arr)
    l = len(arr)
    result = []
    sorted_arr = []
    
    def get_median(sorted_arr):
        sorted_arr_len= len(sorted_arr)
        median = -1
        if sorted_arr_len % 2  == 0: 
            median = (sorted_arr_len // 2) - 1 
        else:
            median = (sorted_arr_len)//2 
        return sorted_arr[median]
    
    def find_position_to_insert(sorted_arr, target):
        l = 0 
        r = len(sorted_arr)-1 
        if target < sorted_arr[0]:
            return -1 
        if target >= sorted_arr[-1]:
            return len(sorted_arr)-1
        while l+1 < r: 
            mid = (l+r)//2
            if sorted_arr[mid] == target:
                while sorted_arr[mid] == target:
                    mid+=1 
                return mid 
            if sorted_arr[mid] < target:
                l = mid 
            else:
                r = mid 
        return l
        
    for i, v  in enumerate(arr):
        if not len(sorted_arr):
            sorted_arr.append(v)
        else:
            position = find_position_to_insert(sorted_arr, v)
            if position == -1:
                sorted_arr = [v] + sorted_arr
            else:
                sorted_arr = sorted_arr[:position+1] + [v] + sorted_arr[position+1:]
            print(sorted_arr)
        result.append(get_median(sorted_arr))
        
    return result


runningMedian([2,4,6,1,3] )
from collections import defaultdict 

import json
 
# Opening JSON file
with open('data.json') as json_file:
    data = json.load(json_file)
 
    # for reading nested data [0] represents
    # the index value of the list
    print(len(data))
    securities_dict = defaultdict(int)
    instrument_type_dict = defaultdict(int)
    instrument_currency_dict = defaultdict(int)
    security_id_dict = defaultdict(int)
    count = 0 
    count_curr = 0
    count_num_legs = 0 

    for exchange in data:
        # print(exchange, "-> ",  len(data[exchange]['Instruments']) )
        for security, security_info  in data[exchange]["Instruments"].items():
            # print(security, security_info)
            # print(getattr(security_info))
            securities_dict[security]+=1
            if securities_dict[security] > 1:
                count += 1
            instrument_type_dict[security_info["InstrumentType"]] += 1
            if "Currency" in security_info:
                instrument_currency_dict[security_info["Currency"]] += 1
                count_curr +=1 
            else:
                instrument_currency_dict[security_info["CurrencyName"]] += 1
                count_curr +=1

            if 'SecurityId' in security_info:
                if security_info["SecurityId"] in security_id_dict:
                    print( "Security ID not Unique :",  security_info["SecurityId"])
                security_id_dict[security_info["SecurityId"]] += 1
            else:
                print("Instrument doesnt have SecurityId", security_info)

            if security_info["InstrumentType"] == "MULTILEG":
                if security_info["NumLegs"]:
                    count_num_legs += 1
                    if security_info["NumLegs"] == ".5":
                        print(security_info)
                        num_legs = 2
                    else:
                        num_legs = int(security_info["NumLegs"])
                    for i in range(num_legs):
                        legs ="Leg" + str(i)
                        if legs not in security_info:
                            print(security_info)
            
    
    print(len(securities_dict))
    print(len(security_id_dict))
    print(instrument_type_dict)
    print(instrument_currency_dict)
    print(count_num_legs)
    print(count)
    


# def get_unique_instrument_types(data):

#     for exchange in data:
#         for _, security_info  in data[exchange]["Instruments"].items():
#             instrument_type_dict[security_info["InstrumentType"]] += 1

# def check_each_instrument_has_securityID(data):
#     count_sec

# def check_unique_security_id(data):
#     securities_dict = defaultdict(int)
#     count = 0 
#     for exchange in data:
#         # print(exchange, "-> ",  len(data[exchange]['Instruments']) )
#         for security, security_info  in data[exchange]["Instruments"].items():
#             securities_dict[security]+=1
#             if securities_dict[security] > 1:
#                 count += 1
