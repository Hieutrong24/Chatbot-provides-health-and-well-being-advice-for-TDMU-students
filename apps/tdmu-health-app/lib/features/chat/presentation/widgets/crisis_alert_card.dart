import 'package:flutter/material.dart';

import '../../../../app/theme/app_colors.dart';

class CrisisAlertCard extends StatelessWidget {
  const CrisisAlertCard({
    super.key,
    required this.onOpenEmergency,
  });

  final VoidCallback onOpenEmergency;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(26),
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Color(0xFFFFF4F7),
            Color(0xFFFFFBFC),
          ],
        ),
        border: Border.all(color: const Color(0xFFF3CEDB)),
        boxShadow: const [
          BoxShadow(
            color: Color(0x18C85C84),
            blurRadius: 22,
            offset: Offset(0, 10),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                width: 48,
                height: 48,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(16),
                  gradient: const LinearGradient(
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                    colors: [
                      Color(0xFFB44C75),
                      Color(0xFFF0A7C3),
                    ],
                  ),
                ),
                child: const Icon(
                  Icons.warning_amber_rounded,
                  color: Colors.white,
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Text(
                  'Cảnh báo an toàn',
                  style: theme.textTheme.titleMedium?.copyWith(
                    fontWeight: FontWeight.w800,
                    color: const Color(0xFF7C3353),
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            'Hệ thống phát hiện nội dung có thể liên quan đến nguy cơ cao. Vui lòng ưu tiên tìm kiếm hỗ trợ khẩn cấp ngay.',
            style: theme.textTheme.bodyMedium?.copyWith(
              color: const Color(0xFF86566A),
              height: 1.45,
              fontWeight: FontWeight.w500,
            ),
          ),
          const SizedBox(height: 14),
          FilledButton.icon(
            onPressed: onOpenEmergency,
            icon: const Icon(Icons.phone_in_talk_rounded),
            label: const Text('Mở hỗ trợ khẩn cấp'),
            style: FilledButton.styleFrom(
              backgroundColor: AppColors.danger,
              foregroundColor: Colors.white,
              elevation: 0,
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(16),
              ),
            ),
          ),
        ],
      ),
    );
  }
}