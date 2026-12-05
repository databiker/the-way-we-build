"""Independent small input/output expectations for the isolated optimization."""
import normalization

for operation in [normalization.january_region, normalization.february_region,
                  normalization.received_region]:
    assert operation(' west ') == 'WEST'
    assert operation('east') == 'EAST'
    assert operation('') == ''
assert normalization.display_label(' Ada ') == 'Ada'
assert normalization.display_label('eAsT') == 'eAsT'
print('PASS: three region callers and case-preserving false positive')
