inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def add_item(inventory):
    print("- NHẬP HÀNG HÓA MỚI -")
    id= input("nhập vào id: ")
    name=input("nhập vào tên món hàng: ")

    if id =="" or name=="":
        print("id và name không được để trống: ")
        return

    quantity= int(input("nhập vào số lượng món hàng: "))
  
    if quantity<0:
        print("số lượng phải lớn hơn 0 !!")
        return
    
    
    new_product= {'id':id, "name": name, "quantity": quantity}
    

    inventory.append(new_product)
    print("- ĐÃ THÊM THÀNH CÔNG -")


def show_inventory(inventory):
    if not inventory:
        print("------ DANH SÁCH TRỐNG ------")
        return
    else:
        print("- DANH SÁCH HÀNG TỒN KHO -")
        print("{:<10} {:<20} {:<15}".format("ID", "| Tên hầng hóa", "| số lượng tồn"))
        for item in inventory:
            print("{:<10} {:<20} {:<1} {:<10}".format(item["id"], '| '+ item["name"], "| " , item["quantity"]  ))

def update_quantity(inventory):
    print("- CẬP NHẬT SỐ LƯỢNG TỒN KHO -")
    id_to_update= input("nhập vào id cần update: ")
    quantity_to_update=int(input("nhập vào số lượng cần update: "))

    for item in inventory:
        if item["id"]== id_to_update:
            item["quantity"] = quantity_to_update
            print("- ĐÃ CẬP NHẬT THÀNH CÔNG -")
            return
    print("KHÔNG TÌM THẤY ID NÀO NHƯ VẬY")

while True:
    print("\n")
    print("="* 40)
    print("QUẢN LÝ KHO HÀNG - GROCERY STORE".center(40))
    print("="*40)
    print("1. Xem danh sách hàng tồn kho")
    print("2. Nhập thêm hàng hóa mới")
    print("3. cập nhật số lượng tồn kho theo ID")
    print("4. thoát chương trình")
    print("="*40)
    choice = input("nhập vào lựa chọn của bạn: ")
    if choice not in["1","2","3","4"]:
        print("vui lồng nhập lại !!")
        continue

    if choice =="1":
        show_inventory(inventory)

    elif choice=="2":
        add_item(inventory)

    elif choice =="3":
        update_quantity(inventory)

    elif choice =="4":
        print("END...")
        break