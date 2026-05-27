def solution(N, number):
    if N == number:
        return 1
    
    answer = -1
    
    arr = [set() for i in range(8)]
    
    # arr = [{5}, {55}, {555}, {5555} ...]
    for i in range(8):
        arr[i].add(int(str(N)*(i+1)))
    

    # arr[i]에 N을 i개 이용하여 만들 수 있는 모든 값을 추가
    # arr[3]은 N을 4개 이용
    # 1개와 3개의 조합, 2개와 2개의 조합, 3개와 1개의 조합으로 arr[3]을 채움
    for i in range(1, 8):
        for j in range(i):
            for a in arr[j]:
                for b in arr[i-j-1]:
                    arr[i].add(a + b)
                    arr[i].add(a - b)
                    arr[i].add(a * b)
                    if b != 0:
                        arr[i].add(a // b)
        
        if number in arr[i]:
            answer = i+1
            break
            
    return answer