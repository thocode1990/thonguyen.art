#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chương trình Quản lý và Thống kê Nhân sự
Author: Assistant
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional


class Employee:
    """Lớp đại diện cho một nhân viên"""
    
    def __init__(self, emp_id: str, name: str, department: str, 
                 position: str, salary: float, hire_date: str, 
                 age: int, email: str = ""):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.position = position
        self.salary = salary
        self.hire_date = hire_date
        self.age = age
        self.email = email
    
    def to_dict(self) -> Dict:
        """Chuyển đổi đối tượng Employee thành dictionary"""
        return {
            'emp_id': self.emp_id,
            'name': self.name,
            'department': self.department,
            'position': self.position,
            'salary': self.salary,
            'hire_date': self.hire_date,
            'age': self.age,
            'email': self.email
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Employee':
        """Tạo đối tượng Employee từ dictionary"""
        return cls(
            emp_id=data['emp_id'],
            name=data['name'],
            department=data['department'],
            position=data['position'],
            salary=data['salary'],
            hire_date=data['hire_date'],
            age=data['age'],
            email=data.get('email', '')
        )
    
    def __str__(self) -> str:
        return f"{self.emp_id} - {self.name} - {self.department} - {self.position}"


class HRManager:
    """Lớp quản lý nhân sự"""
    
    def __init__(self, data_file: str = "employees.json"):
        self.data_file = data_file
        self.employees: Dict[str, Employee] = {}
        self.load_data()
    
    def load_data(self):
        """Tải dữ liệu từ file JSON"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for emp_data in data:
                        emp = Employee.from_dict(emp_data)
                        self.employees[emp.emp_id] = emp
                print(f"✓ Đã tải {len(self.employees)} nhân viên từ {self.data_file}")
            except Exception as e:
                print(f"✗ Lỗi khi tải dữ liệu: {e}")
        else:
            print("ℹ Không tìm thấy file dữ liệu, bắt đầu với danh sách rỗng")
    
    def save_data(self):
        """Lưu dữ liệu vào file JSON"""
        try:
            data = [emp.to_dict() for emp in self.employees.values()]
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            print(f"✓ Đã lưu {len(self.employees)} nhân viên vào {self.data_file}")
        except Exception as e:
            print(f"✗ Lỗi khi lưu dữ liệu: {e}")
    
    def add_employee(self, emp: Employee) -> bool:
        """Thêm nhân viên mới"""
        if emp.emp_id in self.employees:
            print(f"✗ Mã nhân viên {emp.emp_id} đã tồn tại!")
            return False
        self.employees[emp.emp_id] = emp
        print(f"✓ Đã thêm nhân viên: {emp.name}")
        return True
    
    def update_employee(self, emp_id: str, **kwargs) -> bool:
        """Cập nhật thông tin nhân viên"""
        if emp_id not in self.employees:
            print(f"✗ Không tìm thấy nhân viên với mã {emp_id}")
            return False
        
        emp = self.employees[emp_id]
        for key, value in kwargs.items():
            if hasattr(emp, key):
                setattr(emp, key, value)
        
        print(f"✓ Đã cập nhật thông tin nhân viên {emp_id}")
        return True
    
    def delete_employee(self, emp_id: str) -> bool:
        """Xóa nhân viên"""
        if emp_id not in self.employees:
            print(f"✗ Không tìm thấy nhân viên với mã {emp_id}")
            return False
        
        del self.employees[emp_id]
        print(f"✓ Đã xóa nhân viên {emp_id}")
        return True
    
    def search_by_name(self, name: str) -> List[Employee]:
        """Tìm kiếm nhân viên theo tên"""
        results = []
        for emp in self.employees.values():
            if name.lower() in emp.name.lower():
                results.append(emp)
        return results
    
    def search_by_department(self, department: str) -> List[Employee]:
        """Tìm kiếm nhân viên theo phòng ban"""
        return [emp for emp in self.employees.values() 
                if emp.department.lower() == department.lower()]
    
    def get_statistics(self) -> Dict:
        """Thống kê nhân sự"""
        if not self.employees:
            return {}
        
        # Thống kê theo phòng ban
        dept_stats = {}
        for emp in self.employees.values():
            dept = emp.department
            if dept not in dept_stats:
                dept_stats[dept] = {'count': 0, 'total_salary': 0}
            dept_stats[dept]['count'] += 1
            dept_stats[dept]['total_salary'] += emp.salary
        
        # Thống kê theo chức vụ
        position_stats = {}
        for emp in self.employees.values():
            pos = emp.position
            if pos not in position_stats:
                position_stats[pos] = 0
            position_stats[pos] += 1
        
        # Thống kê độ tuổi
        ages = [emp.age for emp in self.employees.values()]
        age_stats = {
            'min': min(ages),
            'max': max(ages),
            'avg': sum(ages) / len(ages)
        }
        
        # Tổng lương
        total_salary = sum(emp.salary for emp in self.employees.values())
        
        return {
            'total_employees': len(self.employees),
            'by_department': dept_stats,
            'by_position': position_stats,
            'age_statistics': age_stats,
            'total_salary': total_salary,
            'average_salary': total_salary / len(self.employees)
        }
    
    def display_employee(self, emp: Employee):
        """Hiển thị thông tin nhân viên"""
        print(f"\n{'='*50}")
        print(f"Mã NV: {emp.emp_id}")
        print(f"Họ tên: {emp.name}")
        print(f"Phòng ban: {emp.department}")
        print(f"Chức vụ: {emp.position}")
        print(f"Lương: {emp.salary:,.0f} VNĐ")
        print(f"Ngày vào làm: {emp.hire_date}")
        print(f"Tuổi: {emp.age}")
        print(f"Email: {emp.email}")
        print(f"{'='*50}")
    
    def display_all_employees(self):
        """Hiển thị tất cả nhân viên"""
        if not self.employees:
            print("\n⚠ Danh sách nhân viên rỗng!")
            return
        
        print(f"\n📋 DANH SÁCH NHÂN VIÊN ({len(self.employees)} người)")
        print(f"{'='*80}")
        print(f"{'Mã NV':<10} {'Họ tên':<25} {'Phòng ban':<20} {'Chức vụ':<15} {'Lương':>15}")
        print(f"{'='*80}")
        
        for emp in sorted(self.employees.values(), key=lambda x: x.emp_id):
            print(f"{emp.emp_id:<10} {emp.name:<25} {emp.department:<20} {emp.position:<15} {emp.salary:>15,.0f}")
        
        print(f"{'='*80}")


def print_menu():
    """In menu chính"""
    print("\n" + "="*60)
    print("🏢 HỆ THỐNG QUẢN LÝ NHÂN SỰ")
    print("="*60)
    print("1. ➕ Thêm nhân viên mới")
    print("2. ✏️ Cập nhật thông tin nhân viên")
    print("3. ❌ Xóa nhân viên")
    print("4. 🔍 Tìm kiếm nhân viên")
    print("5. 📋 Hiển thị danh sách nhân viên")
    print("6. 📊 Thống kê nhân sự")
    print("7. 💾 Lưu dữ liệu")
    print("8. 🚪 Thoát")
    print("="*60)


def input_employee_data() -> Employee:
    """Nhập thông tin nhân viên mới"""
    print("\n--- Nhập thông tin nhân viên ---")
    emp_id = input("Mã nhân viên: ").strip()
    name = input("Họ và tên: ").strip()
    department = input("Phòng ban: ").strip()
    position = input("Chức vụ: ").strip()
    
    while True:
        try:
            salary = float(input("Lương (VNĐ): ").strip())
            break
        except ValueError:
            print("✗ Vui lòng nhập số hợp lệ!")
    
    hire_date = input("Ngày vào làm (YYYY-MM-DD): ").strip()
    
    while True:
        try:
            age = int(input("Tuổi: ").strip())
            break
        except ValueError:
            print("✗ Vui lòng nhập số nguyên hợp lệ!")
    
    email = input("Email (tùy chọn): ").strip()
    
    return Employee(emp_id, name, department, position, salary, hire_date, age, email)


def main():
    """Hàm chính"""
    manager = HRManager()
    
    while True:
        print_menu()
        choice = input("\nChọn chức năng (1-8): ").strip()
        
        if choice == '1':
            # Thêm nhân viên
            emp = input_employee_data()
            manager.add_employee(emp)
        
        elif choice == '2':
            # Cập nhật nhân viên
            emp_id = input("\nNhập mã nhân viên cần cập nhật: ").strip()
            if emp_id in manager.employees:
                manager.display_employee(manager.employees[emp_id])
                print("\nNhập thông tin mới (để trống nếu không thay đổi):")
                
                name = input(f"Họ tên [{manager.employees[emp_id].name}]: ").strip()
                department = input(f"Phòng ban [{manager.employees[emp_id].department}]: ").strip()
                position = input(f"Chức vụ [{manager.employees[emp_id].position}]: ").strip()
                salary_input = input(f"Lương [{manager.employees[emp_id].salary}]: ").strip()
                age_input = input(f"Tuổi [{manager.employees[emp_id].age}]: ").strip()
                email = input(f"Email [{manager.employees[emp_id].email}]: ").strip()
                
                updates = {}
                if name:
                    updates['name'] = name
                if department:
                    updates['department'] = department
                if position:
                    updates['position'] = position
                if salary_input:
                    updates['salary'] = float(salary_input)
                if age_input:
                    updates['age'] = int(age_input)
                if email:
                    updates['email'] = email
                
                if updates:
                    manager.update_employee(emp_id, **updates)
            else:
                print(f"✗ Không tìm thấy nhân viên với mã {emp_id}")
        
        elif choice == '3':
            # Xóa nhân viên
            emp_id = input("\nNhập mã nhân viên cần xóa: ").strip()
            confirm = input(f"Bạn có chắc chắn muốn xóa nhân viên {emp_id}? (y/n): ").strip().lower()
            if confirm == 'y':
                manager.delete_employee(emp_id)
        
        elif choice == '4':
            # Tìm kiếm
            print("\n--- Tìm kiếm ---")
            print("1. Theo tên")
            print("2. Theo phòng ban")
            search_choice = input("Chọn (1-2): ").strip()
            
            if search_choice == '1':
                name = input("Nhập tên cần tìm: ").strip()
                results = manager.search_by_name(name)
            elif search_choice == '2':
                dept = input("Nhập phòng ban: ").strip()
                results = manager.search_by_department(dept)
            else:
                print("✗ Lựa chọn không hợp lệ")
                continue
            
            if results:
                print(f"\nTìm thấy {len(results)} nhân viên:")
                for emp in results:
                    manager.display_employee(emp)
            else:
                print("⚠ Không tìm thấy nhân viên nào!")
        
        elif choice == '5':
            # Hiển thị danh sách
            manager.display_all_employees()
        
        elif choice == '6':
            # Thống kê
            stats = manager.get_statistics()
            if stats:
                print("\n" + "="*60)
                print("📊 BÁO CÁO THỐNG KÊ NHÂN SỰ")
                print("="*60)
                print(f"Tổng số nhân viên: {stats['total_employees']}")
                print(f"Tổng quỹ lương: {stats['total_salary']:,.0f} VNĐ")
                print(f"Lương trung bình: {stats['average_salary']:,.0f} VNĐ")
                
                print(f"\n📁 Theo phòng ban:")
                for dept, data in stats['by_department'].items():
                    print(f"  - {dept}: {data['count']} người, tổng lương: {data['total_salary']:,.0f} VNĐ")
                
                print(f"\n💼 Theo chức vụ:")
                for pos, count in stats['by_position'].items():
                    print(f"  - {pos}: {count} người")
                
                print(f"\n👤 Độ tuổi:")
                print(f"  - Nhỏ nhất: {stats['age_statistics']['min']}")
                print(f"  - Lớn nhất: {stats['age_statistics']['max']}")
                print(f"  - Trung bình: {stats['age_statistics']['avg']:.1f}")
                print("="*60)
            else:
                print("⚠ Chưa có dữ liệu để thống kê!")
        
        elif choice == '7':
            # Lưu dữ liệu
            manager.save_data()
        
        elif choice == '8':
            # Thoát
            confirm = input("Bạn có muốn lưu dữ liệu trước khi thoát? (y/n): ").strip().lower()
            if confirm == 'y':
                manager.save_data()
            print("\n👋 Cảm ơn bạn đã sử dụng hệ thống!")
            break
        
        else:
            print("✗ Lựa chọn không hợp lệ. Vui lòng chọn 1-8.")
        
        # Tự động lưu sau mỗi thao tác
        if choice in ['1', '2', '3']:
            manager.save_data()


if __name__ == "__main__":
    main()
