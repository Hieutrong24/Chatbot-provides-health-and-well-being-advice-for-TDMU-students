import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../domain/entities/resource_entity.dart';
import '../controllers/resource_controller.dart';
import '../widgets/category_chip.dart';
import '../widgets/resource_card.dart';

class ResourceListPage extends ConsumerWidget {
  const ResourceListPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final itemsAsync = ref.watch(resourceListProvider);
    final controller = ref.watch(resourceControllerProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: Colors.transparent,
        foregroundColor: const Color(0xFF173D39),
        title: const Text(
          'Tài nguyên hỗ trợ',
          style: TextStyle(fontWeight: FontWeight.w700),
        ),
      ),
      body: itemsAsync.when(
        data: (items) {
          final categories = controller.buildCategories(items);
          return ListView(
            padding: const EdgeInsets.fromLTRB(16, 8, 16, 20),
            children: [
              _HeroCard(total: items.length),
              const SizedBox(height: 18),
              const Text(
                'Danh mục',
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w800,
                  color: Color(0xFF183E3A),
                ),
              ),
              const SizedBox(height: 10),
              Wrap(
                spacing: 8,
                runSpacing: 8,
                children: categories.map((item) => CategoryChip(label: item)).toList(growable: false),
              ),
              const SizedBox(height: 20),
              const Text(
                'Nội dung nổi bật',
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.w800,
                  color: Color(0xFF183E3A),
                ),
              ),
              const SizedBox(height: 10),
              if (items.isEmpty)
                const Padding(
                  padding: EdgeInsets.symmetric(vertical: 32),
                  child: Center(child: Text('Chưa có tài nguyên phù hợp để hiển thị.')),
                )
              else
                ...items.map(
                  (item) => Padding(
                    padding: const EdgeInsets.only(bottom: 12),
                    child: ResourceCard(
                      item: item,
                      onTap: () => context.push('${RouteNames.resourceDetail}?id=${item.id}'),
                    ),
                  ),
                ),
            ],
          );
        },
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) => Center(child: Padding(
          padding: const EdgeInsets.all(24),
          child: Text('$error', textAlign: TextAlign.center),
        )),
      ),
    );
  }
}

class _HeroCard extends StatelessWidget {
  const _HeroCard({required this.total});

  final int total;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        gradient: const LinearGradient(
          colors: [
            Color(0xFFE4F8F5),
            Color(0xFFD5F1ED),
            Color(0xFFC4EAE4),
          ],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
        boxShadow: [
          BoxShadow(
            color: const Color(0xFF2A9D8F).withOpacity(0.10),
            blurRadius: 22,
            offset: const Offset(0, 10),
          ),
        ],
      ),
      child: Row(
        children: [
          Container(
            height: 54,
            width: 54,
            decoration: BoxDecoration(
              color: Colors.white.withOpacity(0.75),
              borderRadius: BorderRadius.circular(18),
            ),
            child: const Icon(
              Icons.auto_stories_rounded,
              color: Color(0xFF2A9D8F),
              size: 28,
            ),
          ),
          const SizedBox(width: 14),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text(
                  'Kho tài nguyên dành cho bạn',
                  style: TextStyle(
                    fontSize: 17,
                    fontWeight: FontWeight.w800,
                    color: Color(0xFF173D39),
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  'Đang hiển thị $total tài nguyên được đồng bộ từ kho tri thức và bộ dữ liệu cục bộ an toàn.',
                  style: const TextStyle(
                    fontSize: 13.5,
                    height: 1.45,
                    color: Color(0xFF54706D),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
