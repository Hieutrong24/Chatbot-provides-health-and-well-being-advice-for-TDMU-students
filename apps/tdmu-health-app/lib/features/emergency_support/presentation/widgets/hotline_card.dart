import 'package:flutter/material.dart';

class HotlineCard extends StatelessWidget {
  const HotlineCard({super.key, required this.title, required this.subtitle});

  final String title;
  final String subtitle;

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        leading: const CircleAvatar(child: Icon(Icons.local_phone_outlined)),
        title: Text(title),
        subtitle: Text(subtitle),
      ),
    );
  }
}
