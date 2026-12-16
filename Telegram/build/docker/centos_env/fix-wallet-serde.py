import pathlib

checksums = {
    '4148590afebada386688f18773da617792bf2ef03ffc1e4cbd2b1d45b023e0ba': '9a8e94ea7f378bd32cbbd37198a4a91436180c5bb472411e48b5ec2e2124ae9e',
    '67dca2c9c51e58a4791a4b1ed58308b39c64224d349a935ab5039aa360942a48': '41d385c7d4ca58e59fc732af25c3983b67ac852c1a25000afe1175de458b67ad',
    'e7a5d71263a5a7d47b41f6b3f06ba276f10cc18b0931f1799f710578e2309348': 'd540f220d3187173da220f885ab66608367b6574e925011a9353e4badda91d79',
}
for path in pathlib.Path('.').rglob('Cargo.*'):
    if path.name not in ('Cargo.toml', 'Cargo.lock'):
        continue
    original = path.read_text(encoding='utf-8')
    updated = original.replace('1.0.229', '1.0.228')
    for old, new in checksums.items():
        updated = updated.replace(old, new)
    if updated != original:
        path.write_text(updated, encoding='utf-8', newline='\n')
