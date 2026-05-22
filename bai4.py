def backtrack(state, choices , results):
    # base case : đã đạt giải pháp
    if is_solution(state):
        results.append(state.copy()) # lưu giải pháp 
        return
    # duyệt qua tát cả lựa chọn có thể 
    for choice in choices :
        # Kiểm tra lựa chọn có hợp lệ không
        if is_valid(state,choice):
            # 1. choose: thêm lựa chọn vào trạng thái 
            state.append(choice)
            #2. explore: đệ quy tiếp 
            backtrack(state , remaining_choices , results)

            #3 . unchoose: quay lui , bỏ lựa chọn 
            state.pop()