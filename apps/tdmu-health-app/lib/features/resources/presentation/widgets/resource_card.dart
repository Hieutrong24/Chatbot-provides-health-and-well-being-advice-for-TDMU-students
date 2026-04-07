import 'package:flutter/material.dart';

import '../../domain/entities/resource_entity.dart';

class ResourceCard extends StatelessWidget {
  const ResourceCard({super.key, required this.item, required this.onTap});

  final ResourceEntity item;
  final VoidCallback onTap;

  IconData _getIcon(String category) {
    final normalized = category.toLowerCase();

    if (normalized.contains('thư giãn')) return Icons.self_improvement_rounded;
    if (normalized.contains('căng thẳng')) return Icons.psychology_alt_rounded;
    if (normalized.contains('giấc ngủ')) return Icons.bedtime_rounded;
    if (normalized.contains('cảm xúc')) return Icons.favorite_rounded;
    if (normalized.contains('vận động')) return Icons.fitness_center_rounded;
    if (normalized.contains('dinh dưỡng')) return Icons.local_dining_rounded;
    if (normalized.contains('khẩn cấp')) return Icons.support_agent_rounded;

    return Icons.menu_book_rounded;
  }

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: InkWell(
        borderRadius: BorderRadius.circular(24),
        onTap: onTap,
        child: Ink(
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(24),
            border: Border.all(color: const Color(0xFFD9ECE9)),
          ),
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  height: 54,
                  width: 54,
                  decoration: BoxDecoration(
                    color: const Color(0xFFEAF8F5),
                    borderRadius: BorderRadius.circular(18),
                  ),
                  child: Icon(
                    _getIcon(item.category),
                    color: const Color(0xFF2A9D8F),
                    size: 28,
                  ),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                        decoration: BoxDecoration(
                          color: const Color(0xFFEAF8F5),
                          borderRadius: BorderRadius.circular(999),
                        ),
                        child: Text(
                          item.category,
                          style: const TextStyle(
                            fontSize: 11.5,
                            fontWeight: FontWeight.w700,
                            color: Color(0xFF218A7A),
                          ),
                        ),
                      ),
                      const SizedBox(height: 10),
                      Text(
                        item.title,
                        style: const TextStyle(
                          fontSize: 15.5,
                          fontWeight: FontWeight.w800,
                          height: 1.35,
                          color: Color(0xFF1C403D),
                        ),
                      ),
                      const SizedBox(height: 8),
                      Text(
                        item.preview,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: const TextStyle(
                          fontSize: 13.5,
                          height: 1.5,
                          color: Color(0xFF607976),
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
