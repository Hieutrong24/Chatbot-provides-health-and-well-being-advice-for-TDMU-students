class ProfilePreferencesEntity {
  const ProfilePreferencesEntity({
    required this.supportTone,
    required this.quickCheckinEnabled,
    required this.showEmergencyShortcuts,
  });

  final String supportTone;
  final bool quickCheckinEnabled;
  final bool showEmergencyShortcuts;

  ProfilePreferencesEntity copyWith({
    String? supportTone,
    bool? quickCheckinEnabled,
    bool? showEmergencyShortcuts,
  }) {
    return ProfilePreferencesEntity(
      supportTone: supportTone ?? this.supportTone,
      quickCheckinEnabled: quickCheckinEnabled ?? this.quickCheckinEnabled,
      showEmergencyShortcuts: showEmergencyShortcuts ?? this.showEmergencyShortcuts,
    );
  }
}
