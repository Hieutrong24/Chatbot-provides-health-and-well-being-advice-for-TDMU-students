import 'package:flutter/material.dart';

class UrgentWarningBanner extends StatelessWidget {
  const UrgentWarningBanner({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: const Color(0xFFFFEEF1),
        borderRadius: BorderRadius.circular(20),
      ),
      child: const Text(
        'Nếu bạn hoặc người khác đang ở tình huống nguy hiểm tức thời, hãy gọi hỗ trợ khẩn cấp ngay và tìm một người đáng tin cậy ở gần.',
      ),
    );
  }
}
