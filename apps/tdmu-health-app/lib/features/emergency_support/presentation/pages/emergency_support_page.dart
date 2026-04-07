import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../domain/entities/emergency_contact_entity.dart';
import '../controllers/emergency_controller.dart';
import '../widgets/hotline_card.dart';
import '../widgets/urgent_warning_banner.dart';

class EmergencySupportPage extends ConsumerWidget {
  const EmergencySupportPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final items = ref.watch(emergencyControllerProvider).contacts();
    return Scaffold(
      appBar: AppBar(title: const Text('Hỗ trợ khẩn cấp')),
      body: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          const UrgentWarningBanner(),
          const SizedBox(height: 16),
          ...items.map((item) => Padding(
                padding: const EdgeInsets.only(bottom: 12),
                child: HotlineCard(
                  title: _buildTitle(item),
                  subtitle: item.description,
                ),
              )),
        ],
      ),
    );
  }

  String _buildTitle(EmergencyContactEntity item) {
    if (item.phoneNumber != null && item.phoneNumber!.trim().isNotEmpty) {
      return '${item.name} • ${item.phoneNumber}';
    }
    return item.name;
  }
}
