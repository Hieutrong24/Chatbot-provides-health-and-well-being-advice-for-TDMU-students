class ConsentEntity {
  const ConsentEntity({
    required this.acceptedPrivacy,
    required this.acceptedSupportScope,
    required this.acceptedEmergencyNotice,
  });

  final bool acceptedPrivacy;
  final bool acceptedSupportScope;
  final bool acceptedEmergencyNotice;

  bool get isValid => acceptedPrivacy && acceptedSupportScope && acceptedEmergencyNotice;
}
