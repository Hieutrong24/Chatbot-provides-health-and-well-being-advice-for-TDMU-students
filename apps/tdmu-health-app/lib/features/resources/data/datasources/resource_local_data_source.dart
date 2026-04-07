import '../../domain/entities/resource_entity.dart';

class ResourceLocalDataSource {
  final List<ResourceEntity> _items = const [
    ResourceEntity(
      id: '1',
      title: 'Hít thở để bình tĩnh',
      category: 'Thư giãn',
      content: 'Hít vào chậm trong 4 giây, giữ 4 giây, sau đó thở ra trong 6 giây. Lặp lại 5 lần.',
    ),
    ResourceEntity(
      id: '2',
      title: 'Nguyên tắc ngủ nghỉ lành mạnh',
      category: 'Lối sống',
      content: 'Duy trì giờ đi ngủ đều đặn, hạn chế sử dụng màn hình trước khi ngủ và tránh dùng caffeine vào cuối ngày.',
    ),
    ResourceEntity(
      id: '3',
      title: 'Giảm căng thẳng khi học tập',
      category: 'Học tập',
      content: 'Chia công việc thành các bước nhỏ, sử dụng bộ đếm thời gian và xen kẽ thời gian tập trung với các khoảng nghỉ ngắn.',
    ),
  ];

  List<ResourceEntity> getResources() => _items;
  ResourceEntity getById(String id) => _items.firstWhere((e) => e.id == id);
}