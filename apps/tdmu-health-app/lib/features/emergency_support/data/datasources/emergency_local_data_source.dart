import '../../domain/entities/emergency_contact_entity.dart';

class EmergencyLocalDataSource {
  List<EmergencyContactEntity> getContacts() => const [
        EmergencyContactEntity(
          id: 'medical-115',
          name: '115',
          description: 'Cấp cứu y tế khẩn cấp khi có nguy cơ trực tiếp tới sức khỏe hoặc tính mạng.',
          phoneNumber: '115',
          actionLabel: 'Gọi cấp cứu',
          available247: true,
        ),
        EmergencyContactEntity(
          id: 'social-111',
          name: '111',
          description: 'Tổng đài hỗ trợ khẩn cấp quốc gia dành cho các tình huống cần can thiệp ngay.',
          phoneNumber: '111',
          actionLabel: 'Gọi ngay',
          available247: true,
        ),
        EmergencyContactEntity(
          id: 'campus-support',
          name: 'Phòng Công tác Sinh viên',
          description: 'Đầu mối hỗ trợ sinh viên trong trường khi cần kết nối tư vấn và hướng dẫn tiếp cận dịch vụ.',
          actionLabel: 'Liên hệ nhà trường',
          available247: false,
        ),
      ];
}
