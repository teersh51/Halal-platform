import 'package:flutter/material.dart';
import 'package:halal_investment_platform/core/constants/legal_texts.dart';

class DisclaimerBanner extends StatelessWidget {
  const DisclaimerBanner({super.key});

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(12),
      color: Colors.amber[50], // Light yellow warning color
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              const Icon(Icons.warning_amber_rounded, color: Colors.orange),
              const SizedBox(width: 8),
              Text(
                'Legal Disclaimer',
                style: TextStyle(
                  color: Colors.orange[800],
                  fontWeight: FontWeight.bold,
                ),
              ),
            ],
          ),
          const SizedBox(height: 8),
          Text(
            LegalTexts.riskDisclaimer,
            style: TextStyle(
              color: Colors.brown[900],
              fontSize: 12,
            ),
          ),
          const SizedBox(height: 4),
          Text(
            LegalTexts.noGuarantee,
            style: TextStyle(
              color: Colors.brown[900],
              fontSize: 12,
              fontStyle: FontStyle.italic,
            ),
          ),
        ],
      ),
    );
  }
}
