from agent import create_travel_agent
from langchain_core.messages import HumanMessage

# Define 5 representative test cases 
TEST_CASES = [
    "Tôi muốn đi Đà Lạt từ Hà Nội vào 20/05, ngân sách 10 triệu cho 2 người. Tìm vé và chỗ ở rẻ nhất nhé.",
    "Bên bạn có gợi ý về khách sạn ở Phú Quốc cho người đi du lịch bụi không?",
    "Chào bạn, mình dự định đi Hà Nội chơi mà chưa biết tốn bao nhiêu. Bạn tính giúp mình ngân sách sơ bộ được không?",
    "Hãy viết code giúp tôi một chức năng đăng nhập bằng Python.",
    "Tìm chuyến bay từ Sapa đến Cà Mau vào ngày mai."
]

# Initialize Agent (debug=True has been set in agent.py)
agent = create_travel_agent()

print("#" * 70)
print("BẮT ĐẦU CHẠY LOG KIỂM THỬ - HÀNH ĐỘNG: COPY TOÀN BỘ NỘI DUNG TỪ ĐÂY")
print("#" * 70)

for i, query in enumerate(TEST_CASES):
    print(f"\n\n{'='*20} [TEST CASE {i+1}] Query: {query} {'='*20}")
    try:
        # Agent.invoke will now automatically print detailed debug logs due to debug=True
        response = agent.invoke({"messages": [HumanMessage(content=query)]})
        
        print(f"\n[KẾT QUẢ CUỐI CÙNG TỪ AGENT {i+1}]:")
        print("-" * 40)
        print(response["messages"][-1].content)
        print("-" * 40)
    except Exception as e:
        print(f"\n[LỖI TẠI TEST CASE {i+1}]: {e}")

print("\n" + "#" * 70)
print("KẾT THÚC QUÁ TRÌNH GHI LOG - HÃY DÁN VÀO FILE test_results.md")
print("#" * 70)
