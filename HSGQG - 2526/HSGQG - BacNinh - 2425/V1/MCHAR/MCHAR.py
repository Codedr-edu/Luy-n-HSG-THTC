finp = open("MCHAR.INP", 'r')
fout = open("MCHAR.OUT", 'w')
n = int(finp.readline())
a = [int(i) for i in finp.readline().split()]

dp_a = [1] * n
dp_b = [0] * n
dp_c = [0] * n
dp_d = [0] * n

# Duyệt qua các phần tử của dãy số
for i in range(n):
    # Luôn có thể bắt đầu một dãy tăng mới
    dp_a[i] = 1
    # Tìm kiếm các phần tử trước đó
    for j in range(i):
        # Cập nhật cho dp_a (đoạn tăng đầu tiên)
        if a[i] > a[j]:
            dp_a[i] = max(dp_a[i], dp_a[j] + 1)

        # Cập nhật cho dp_b (đoạn giảm thứ hai)
        # Nối một dãy tăng với một phần tử giảm
        if a[i] < a[j] and dp_a[j] > 0:
            dp_b[i] = max(dp_b[i], dp_a[j] + 1)
        # Nối một dãy tăng-giảm với một phần tử giảm
        if a[i] < a[j] and dp_b[j] > 0:
            dp_b[i] = max(dp_b[i], dp_b[j] + 1)

        # Cập nhật cho dp_c (đoạn tăng thứ ba)
        # Nối một dãy tăng-giảm với một phần tử tăng
        if a[i] > a[j] and dp_b[j] > 0:
            dp_c[i] = max(dp_c[i], dp_b[j] + 1)
        # Nối một dãy tăng-giảm-tăng với một phần tử tăng
        if a[i] > a[j] and dp_c[j] > 0:
            dp_c[i] = max(dp_c[i], dp_c[j] + 1)

        # Cập nhật cho dp_d (đoạn giảm thứ tư)
        # Nối một dãy tăng-giảm-tăng với một phần tử giảm
        if a[i] < a[j] and dp_c[j] > 0:
            dp_d[i] = max(dp_d[i], dp_c[j] + 1)
        # Nối một dãy tăng-giảm-tăng-giảm với một phần tử giảm
        if a[i] < a[j] and dp_d[j] > 0:
            dp_d[i] = max(dp_d[i], dp_d[j] + 1)

# Tìm kết quả lớn nhất trong mảng dp_d
max_len = 0
for length in dp_d:
    if length > max_len:
        max_len = length
fout.write(str(max_len) + "\n")
fout.close()
finp.close()
