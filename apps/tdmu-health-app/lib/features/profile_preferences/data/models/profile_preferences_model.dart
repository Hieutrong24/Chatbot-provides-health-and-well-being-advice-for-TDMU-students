import '../../domain/entities/profile_preferences_entity.dart';

class ProfilePreferencesModel extends ProfilePreferencesEntity {
  const ProfilePreferencesModel({
    required super.supportTone,
    required super.quickCheckinEnabled,
    required super.showEmergencyShortcuts,
  });

  factory ProfilePreferencesModel.defaults() {
    return const ProfilePreferencesModel(
      supportTone: 'gentle',
      quickCheckinEnabled: true,
      showEmergencyShortcuts: true,
    );
  }

  factory ProfilePreferencesModel.fromJson(Map<String, dynamic> json) {
    return ProfilePreferencesModel(
      supportTone: json['support_tone']?.toString() == 'direct' ? 'direct' : 'gentle',
      quickCheckinEnabled: json['quick_checkin_enabled'] as bool? ?? true,
      showEmergencyShortcuts: json['show_emergency_shortcuts'] as bool? ?? true,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'support_tone': supportTone,
      'quick_checkin_enabled': quickCheckinEnabled,
      'show_emergency_shortcuts': showEmergencyShortcuts,
    };
  }
}
