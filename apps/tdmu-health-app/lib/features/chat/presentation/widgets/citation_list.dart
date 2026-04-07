import 'package:flutter/material.dart';

class CitationList extends StatelessWidget {
  const CitationList({super.key, required this.items});

  final List<String> items;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    if (items.isEmpty) return const SizedBox.shrink();

    return Wrap(
      spacing: 8,
      runSpacing: 8,
      children: items
          .map(
            (e) => Container(
          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(18),
            gradient: const LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: [
                Color(0xFFFFF8FC),
                Color(0xFFF8F2FD),
              ],
            ),
            border: Border.all(
              color: const Color(0xFFE6D8F2),
            ),
            boxShadow: const [
              BoxShadow(
                color: Color(0x105B3F98),
                blurRadius: 14,
                offset: Offset(0, 6),
              ),
            ],
          ),
          child: Row(
            mainAxisSize: MainAxisSize.min,
            children: [
              Container(
                width: 22,
                height: 22,
                decoration: const BoxDecoration(
                  shape: BoxShape.circle,
                  gradient: LinearGradient(
                    colors: [
                      Color(0xFF7350BC),
                      Color(0xFFE09ACD),
                    ],
                  ),
                ),
                child: const Icon(
                  Icons.auto_stories_rounded,
                  size: 12,
                  color: Colors.white,
                ),
              ),
              const SizedBox(width: 8),
              Flexible(
                child: Text(
                  e,
                  style: theme.textTheme.bodySmall?.copyWith(
                    color: const Color(0xFF5A4678),
                    fontWeight: FontWeight.w700,
                    height: 1.35,
                  ),
                ),
              ),
            ],
          ),
        ),
      )
          .toList(),
    );
  }
}