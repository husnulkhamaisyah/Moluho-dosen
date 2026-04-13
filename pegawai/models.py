# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AccountsProfile(models.Model):
    id = models.BigAutoField(primary_key=True)
    role = models.CharField(max_length=20)
    user = models.OneToOneField('AuthUser', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'accounts_profile'


class AuditLog(models.Model):
    id_audit = models.AutoField(primary_key=True)
    id_user = models.ForeignKey('Users', models.DO_NOTHING, db_column='id_user', blank=True, null=True)
    action = models.CharField(max_length=100)
    table_name = models.CharField(max_length=100, blank=True, null=True)
    record_id = models.IntegerField(blank=True, null=True)
    old_values = models.TextField(blank=True, null=True)
    new_values = models.TextField(blank=True, null=True)
    ip_address = models.CharField(max_length=50, blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'audit_log'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class HomebaseDosen(models.Model):
    id_homebase = models.AutoField(primary_key=True)
    id_pegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='id_pegawai')
    tprodi = models.ForeignKey('Tprogramstudi', models.DO_NOTHING)
    is_current = models.IntegerField(blank=True, null=True)
    tmt_homebase = models.DateField()
    tanggal_selesai = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'homebase_dosen'


class KartuPegawai(models.Model):
    id_karpeg = models.AutoField(primary_key=True)
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    nomor_karpeg = models.CharField(unique=True, max_length=50)
    tanggal_terbit = models.DateField()
    masa_berlaku = models.DateField(blank=True, null=True)
    file_karpeg = models.CharField(max_length=500, blank=True, null=True)
    is_active = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'kartu_pegawai'


class OauthClients(models.Model):
    id_client = models.AutoField(primary_key=True)
    client_id = models.CharField(unique=True, max_length=100)
    client_secret_hash = models.CharField(max_length=255)
    client_name = models.CharField(max_length=200)
    allowed_scopes = models.TextField(blank=True, null=True)
    redirect_uris = models.TextField(blank=True, null=True)
    grant_types = models.CharField(max_length=200, blank=True, null=True)
    is_active = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'oauth_clients'


class OauthTokens(models.Model):
    id_token = models.AutoField(primary_key=True)
    access_token = models.CharField(unique=True, max_length=500)
    refresh_token = models.CharField(max_length=500, blank=True, null=True)
    id_user = models.ForeignKey('Users', models.DO_NOTHING, db_column='id_user', blank=True, null=True)
    id_client = models.ForeignKey(OauthClients, models.DO_NOTHING, db_column='id_client', blank=True, null=True)
    token_type = models.CharField(max_length=50, blank=True, null=True)
    scopes = models.TextField(blank=True, null=True)
    expires_at = models.DateTimeField()
    refresh_token_expires_at = models.DateTimeField()
    is_revoked = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'oauth_tokens'


class Permissions(models.Model):
    id_permission = models.AutoField(primary_key=True)
    permission_name = models.CharField(unique=True, max_length=100)
    description = models.TextField(blank=True, null=True)
    resource = models.CharField(max_length=100, blank=True, null=True)
    action = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'permissions'


class Rcuti(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    id_jeniscuti = models.ForeignKey('Tcuti', models.DO_NOTHING, db_column='id_jeniscuti', blank=True, null=True)
    nosurat = models.CharField(db_column='noSurat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    mulaicuti = models.DateField(db_column='mulaiCuti', blank=True, null=True)  # Field name made lowercase.
    akhircuti = models.DateField(db_column='akhirCuti', blank=True, null=True)  # Field name made lowercase.
    lamacuti = models.CharField(db_column='lamaCuti', max_length=20, blank=True, null=True)  # Field name made lowercase.
    pengurangan_hari_libur = models.IntegerField(blank=True, null=True)
    filesurat = models.CharField(db_column='fileSurat', max_length=500, blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rcuti'
        unique_together = (('tpegawai', 'mulaicuti', 'akhircuti'),)


class Rhubungankeluarga(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tkeluarga_idkeluarga = models.ForeignKey('Tkeluarga', models.DO_NOTHING, db_column='tKeluarga_idKeluarga', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'rhubungankeluarga'


class RiwayatImpassing(models.Model):
    id_impassing = models.AutoField(primary_key=True)
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    nomor_sk = models.CharField(max_length=100)
    tanggal_sk = models.DateField()
    tmt_impassing = models.DateField()
    pejabat_penetap = models.CharField(max_length=200, blank=True, null=True)
    masa_kerja_tahun = models.IntegerField()
    masa_kerja_bulan = models.IntegerField(blank=True, null=True)
    file_sk = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'riwayat_impassing'


class RiwayatPmk(models.Model):
    id_pmk = models.AutoField(primary_key=True)
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    nomor_pmk = models.CharField(max_length=100)
    tanggal_pmk = models.DateField()
    pejabat_penetap = models.CharField(max_length=200, blank=True, null=True)
    tmt_pmk = models.DateField()
    tambahan_mk_tahun = models.IntegerField(blank=True, null=True)
    tambahan_mk_bulan = models.IntegerField(blank=True, null=True)
    pengurangan_mk_tahun = models.IntegerField(blank=True, null=True)
    pengurangan_mk_bulan = models.IntegerField(blank=True, null=True)
    selisih_mk_tahun = models.IntegerField(blank=True, null=True)
    selisih_mk_bulan = models.IntegerField(blank=True, null=True)
    file_sk = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'riwayat_pmk'


class Riwayatkgb(models.Model):
    id_kgb = models.AutoField(primary_key=True)
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    nomor_kgb = models.CharField(max_length=100)
    tanggal_kgb = models.DateField()
    tmt_kgb = models.DateField()
    pejabat_penetap = models.CharField(max_length=200, blank=True, null=True)
    masa_kerja_tahun = models.IntegerField()
    masa_kerja_bulan = models.IntegerField()
    tmt_kgb_berikutnya = models.DateField(blank=True, null=True)
    file_sk = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'riwayatkgb'


class RjabatanTambahanDosen(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    tpjabatan = models.ForeignKey('Tpjabatan', models.DO_NOTHING, db_column='tpJabatan_id')  # Field name made lowercase.
    ttugastambahan = models.ForeignKey('Tptugastambahan', models.DO_NOTHING, db_column='tTugasTambahan_id')  # Field name made lowercase.
    id_unit = models.ForeignKey('Tunitkerja', models.DO_NOTHING, db_column='id_unit')
    nomor_sk = models.CharField(max_length=100, blank=True, null=True)
    tanggal_sk = models.DateField(blank=True, null=True)
    tmt_jab = models.DateField()
    masa_jabatan_tahun = models.IntegerField(blank=True, null=True)
    masa_jabatan_bulan = models.IntegerField(blank=True, null=True)
    tunjangan_jabatan = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    is_current = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rjabatan_tambahan_dosen'


class Rkjabatan(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tkjabatan = models.ForeignKey('Tkjabatan', models.DO_NOTHING, db_column='tkJabatan_id', blank=True, null=True)  # Field name made lowercase.
    tmt = models.DateField(db_column='TMT', blank=True, null=True)  # Field name made lowercase.
    nosurat = models.CharField(db_column='noSurat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    file_sk = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rkjabatan'
        unique_together = (('tpegawai', 'tmt'),)


class Rmutasi(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tunitkerja = models.ForeignKey('Tunitkerja', models.DO_NOTHING, db_column='tUnitKerja_id')  # Field name made lowercase.
    tmt = models.DateField(db_column='TMT', blank=True, null=True)  # Field name made lowercase.
    nosurat = models.CharField(db_column='noSurat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    file = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rmutasi'
        unique_together = (('tpegawai', 'tmt'),)


class RolePermissions(models.Model):
    id_role_permission = models.AutoField(primary_key=True)
    role = models.CharField(max_length=50)
    id_permission = models.ForeignKey(Permissions, models.DO_NOTHING, db_column='id_permission')
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'role_permissions'
        unique_together = (('role', 'id_permission'),)


class Rpangkatgolongan(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tpangkatgolongan = models.ForeignKey('Tpangkatgolongan', models.DO_NOTHING, db_column='tPangkatGolongan_id', blank=True, null=True)  # Field name made lowercase.
    tmt = models.DateField(db_column='TMT', blank=True, null=True)  # Field name made lowercase.
    nosk = models.CharField(db_column='noSk', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    pejabatpenetap = models.CharField(db_column='pejabatPenetap', max_length=100, blank=True, null=True)  # Field name made lowercase.
    file_sk = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'rpangkatgolongan'
        unique_together = (('tpegawai', 'tmt'),)


class Rpendidikan(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tpendidikan = models.ForeignKey('Tpendidikan', models.DO_NOTHING, db_column='tPendidikan_id', blank=True, null=True)  # Field name made lowercase.
    lembagapendidikan = models.CharField(db_column='lembagaPendidikan', max_length=100, blank=True, null=True)  # Field name made lowercase.
    jurusan = models.CharField(max_length=100, blank=True, null=True)
    noijazah = models.CharField(db_column='noIjazah', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tahunlulus = models.IntegerField(db_column='tahunLulus', blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rpendidikan'
        unique_together = (('tpegawai', 'tpendidikan', 'noijazah'),)


class Rpenghargaan(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tpenghargaan = models.ForeignKey('Tpenghargaan', models.DO_NOTHING, db_column='tPenghargaan_id', blank=True, null=True)  # Field name made lowercase.
    nosurat = models.CharField(db_column='noSurat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    pejabatpenetap = models.CharField(db_column='pejabatPenetap', max_length=100, blank=True, null=True)  # Field name made lowercase.
    file_sk = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rpenghargaan'


class Rpjabatan(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tpjabatan = models.ForeignKey('Tpjabatan', models.DO_NOTHING, db_column='tpJabatan_id', blank=True, null=True)  # Field name made lowercase.
    tmt = models.DateField(db_column='TMT', blank=True, null=True)  # Field name made lowercase.
    nosurat = models.CharField(db_column='noSurat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rpjabatan'
        unique_together = (('tpegawai', 'tmt'),)


class Rstatuspegawai(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    stpegawai = models.ForeignKey('Stpegawai', models.DO_NOTHING, db_column='stPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tmt = models.DateField(db_column='TMT', blank=True, null=True)  # Field name made lowercase.
    nosk = models.CharField(db_column='noSk', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsurat = models.DateField(db_column='tanggalSurat', blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rstatuspegawai'


class Rtugasbelajar(models.Model):
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    nosk = models.CharField(db_column='noSk', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tanggalsk = models.DateField(db_column='tanggalSk', blank=True, null=True)  # Field name made lowercase.
    tmtmulai = models.DateField(db_column='tmtMulai', blank=True, null=True)  # Field name made lowercase.
    tmtakhir = models.DateField(db_column='tmtAkhir', blank=True, null=True)  # Field name made lowercase.
    lembagapendidikan = models.CharField(db_column='lembagaPendidikan', max_length=100, blank=True, null=True)  # Field name made lowercase.
    jurusan = models.CharField(max_length=100, blank=True, null=True)
    oleh_pejabat = models.CharField(max_length=200, blank=True, null=True)
    file_sk = models.CharField(max_length=500, blank=True, null=True)
    status_belajar = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'rtugasbelajar'


class Stpegawai(models.Model):
    statuspegawai = models.CharField(db_column='StatusPegawai', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'stpegawai'


class Tagama(models.Model):
    agama = models.CharField(max_length=45, blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tagama'

    def __str__(self):
        return self. agama


class Tcuti(models.Model):
    jeniscuti = models.CharField(db_column='jenisCuti', max_length=100, blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tcuti'


class Tdokumenpegawai(models.Model):
    iddokumen = models.AutoField(db_column='idDokumen', primary_key=True)  # Field name made lowercase.
    tpegawai = models.ForeignKey('Tpegawai', models.DO_NOTHING, db_column='tPegawai_id')  # Field name made lowercase.
    tjenisdokumen = models.ForeignKey('Tjenisdokumen', models.DO_NOTHING, db_column='tJenisDokumen_id')  # Field name made lowercase.
    nomordokumen = models.CharField(db_column='nomorDokumen', max_length=100, blank=True, null=True)  # Field name made lowercase.
    file_path = models.CharField(max_length=500, blank=True, null=True)
    status = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tdokumenpegawai'


class Tgajipokok(models.Model):
    id_gaji = models.AutoField(primary_key=True)
    mkg_tahun = models.IntegerField(blank=True, null=True)
    gaji_pokok = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    tpangkatgolongan = models.ForeignKey('Tpangkatgolongan', models.DO_NOTHING, db_column='tPangkatGolongan_id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tgajipokok'


class Tjenisdokumen(models.Model):
    idjenis = models.AutoField(db_column='idJenis', primary_key=True)  # Field name made lowercase.
    namadokumen = models.CharField(db_column='namaDokumen', max_length=100)  # Field name made lowercase.
    keterangan = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tjenisdokumen'


class Tjk(models.Model):
    jeniskelamin = models.CharField(db_column='JenisKelamin', max_length=45, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tjk'

    def __str__(self):
        return self. jeniskelamin


class Tjurusan(models.Model):
    id_jurusan = models.AutoField(primary_key=True)
    id_fakultas = models.ForeignKey('Tunitkerja', models.DO_NOTHING, db_column='id_fakultas')
    kode_jurusan = models.CharField(max_length=20, blank=True, null=True)
    nama_jurusan = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'tjurusan'


class Tkeluarga(models.Model):
    idkeluarga = models.AutoField(db_column='idKeluarga', primary_key=True)  # Field name made lowercase.
    nama = models.CharField(max_length=100, blank=True, null=True)
    hubungan = models.CharField(max_length=45, blank=True, null=True)
    tanggallahir = models.DateField(db_column='tanggalLahir', blank=True, null=True)  # Field name made lowercase.
    nik = models.CharField(max_length=16, blank=True, null=True)
    pekerjaan = models.CharField(max_length=100, blank=True, null=True)
    tanggal_nikah = models.DateField(blank=True, null=True)
    nomor_surat_nikah = models.CharField(max_length=100, blank=True, null=True)
    nomor_karis_karsu = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tkeluarga'


class Tkjabatan(models.Model):
    namajabatan = models.CharField(db_column='NamaJabatan', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tklasifikasijabatan = models.ForeignKey('Tklasifikasijabatan', models.DO_NOTHING, db_column='tklasifikasiJabatan_id', blank=True, null=True)  # Field name made lowercase.
    tunjangan = models.CharField(max_length=45, blank=True, null=True)
    grade = models.CharField(max_length=45, blank=True, null=True)
    eselon = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tkjabatan'


class Tklasifikasijabatan(models.Model):
    namaklasifikasi = models.CharField(db_column='namaKlasifikasi', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tklasifikasijabatan'


class Tpangkatgolongan(models.Model):
    pangkat = models.CharField(db_column='Pangkat', max_length=100, blank=True, null=True)  # Field name made lowercase.
    golongan = models.CharField(db_column='Golongan', max_length=20, blank=True, null=True)  # Field name made lowercase.
    ruang = models.CharField(db_column='Ruang', max_length=20, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tpangkatgolongan'

    def __str__(self):
        return f"{self.pangkat} {self.golongan}/{self.ruang}"

class Tpegawai(models.Model):
    nip = models.CharField(unique=True, max_length=45, blank=True, null=True)
    nuptk = models.CharField(unique=True, max_length=45, blank=True, null=True)
    nidn = models.CharField(unique=True, max_length=20, blank=True, null=True)
    nidk = models.CharField(unique=True, max_length=20, blank=True, null=True)
    nitk = models.CharField(unique=True, max_length=20, blank=True, null=True)
    nik = models.CharField(unique=True, max_length=16, blank=True, null=True)
    nama_pegawai = models.CharField(max_length=100)
    tempat_lahir = models.CharField(max_length=100, blank=True, null=True)
    tanggal_lahir = models.DateField(blank=True, null=True)
    notelp = models.CharField(db_column='noTelp', max_length=20, blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(unique=True, max_length=100, blank=True, null=True)
    alamat = models.CharField(max_length=200, blank=True, null=True)
    goldar = models.CharField(max_length=5, blank=True, null=True)
    foto = models.CharField(max_length=500, blank=True, null=True)
    trolepegawai = models.ForeignKey('Trolepegawai', models.DO_NOTHING, db_column='tRolePegawai_id', blank=True, null=True)  # Field name made lowercase.
    status_aktif_pegawai = models.CharField(max_length=45, blank=True, null=True)
    tagama = models.ForeignKey(Tagama, models.DO_NOTHING, db_column='tAgama_id', blank=True, null=True)  # Field name made lowercase.
    tjk = models.ForeignKey(Tjk, models.DO_NOTHING, db_column='tJk_id', blank=True, null=True)  # Field name made lowercase.
    glr_blkg = models.CharField(max_length=100, blank=True, null=True)
    glr_dpn = models.CharField(max_length=100, blank=True, null=True)
    h_hj = models.CharField(db_column='H_HJ', max_length=50, blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tpegawai'
    
    def __str__(self):
        return f"{self.nip}-{self.nama_pegawai}"


class Tpendidikan(models.Model):
    jenjang = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tpendidikan'


class Tpenghargaan(models.Model):
    jenispenghargaan = models.CharField(db_column='JenisPenghargaan', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tpenghargaan'


class Tpensiun(models.Model):
    idpensiun = models.AutoField(db_column='idPensiun', primary_key=True)  # Field name made lowercase.
    tpegawai = models.ForeignKey(Tpegawai, models.DO_NOTHING, db_column='tPegawai_id', blank=True, null=True)  # Field name made lowercase.
    tpangkatgolongan = models.ForeignKey(Tpangkatgolongan, models.DO_NOTHING, db_column='tPangkatGolongan_id', blank=True, null=True)  # Field name made lowercase.
    tanggalpensiun = models.DateField(db_column='tanggalPensiun', blank=True, null=True)  # Field name made lowercase.
    kategoripensiun = models.CharField(db_column='kategoriPensiun', max_length=45, blank=True, null=True)  # Field name made lowercase.
    masakerjapensiun = models.CharField(db_column='masaKerjaPensiun', max_length=45, blank=True, null=True)  # Field name made lowercase.
    noskpensiun = models.CharField(db_column='noSkPensiun', max_length=100, blank=True, null=True)  # Field name made lowercase.
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'tpensiun'


class Tpjabatan(models.Model):
    namajabatan = models.CharField(db_column='NamaJabatan', max_length=100, blank=True, null=True)  # Field name made lowercase.
    tpklasifikasijabatan = models.ForeignKey('Tpklasifikasijabatan', models.DO_NOTHING, db_column='tpklasifikasiJabatan_id', blank=True, null=True)  # Field name made lowercase.
    gaji = models.CharField(max_length=45, blank=True, null=True)
    tunjangan = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tpjabatan'


class Tpklasifikasijabatan(models.Model):
    namaklasifikasi = models.CharField(db_column='namaKlasifikasi', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tpklasifikasijabatan'


class Tprogramstudi(models.Model):
    id_prodi = models.AutoField(primary_key=True)
    kode_prodi = models.CharField(unique=True, max_length=20)
    nama_prodi = models.CharField(max_length=200)
    id_jenjang = models.ForeignKey(Tpendidikan, models.DO_NOTHING, db_column='id_jenjang', blank=True, null=True)
    id_jurusan = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'tprogramstudi'
        unique_together = (('nama_prodi', 'id_jenjang'),)


class Tptugastambahan(models.Model):
    namatugastambahan = models.CharField(db_column='namaTugasTambahan', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'tptugastambahan'


class Trolepegawai(models.Model):
    role_aktif = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'trolepegawai'


class Tunitkerja(models.Model):
    nama_unit = models.CharField(max_length=45, blank=True, null=True)
    unitkerja = models.CharField(db_column='UnitKerja', max_length=200, blank=True, null=True)  # Field name made lowercase.
    kodeunit = models.CharField(db_column='KodeUnit', max_length=20, blank=True, null=True)  # Field name made lowercase.
    jenisunit = models.CharField(db_column='JenisUnit', max_length=45, blank=True, null=True)  # Field name made lowercase.
    nama_singkat = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'tunitkerja'


class Users(models.Model):
    id_user = models.AutoField(primary_key=True)
    username = models.CharField(unique=True, max_length=100)
    password_hash = models.CharField(max_length=255)
    id_pegawai = models.ForeignKey(Tpegawai, models.DO_NOTHING, db_column='id_pegawai', blank=True, null=True)
    role = models.CharField(max_length=10)
    is_verified = models.IntegerField(blank=True, null=True)
    reset_token = models.CharField(max_length=255, blank=True, null=True)
    reset_token_expires = models.DateTimeField()
    last_login = models.DateTimeField()
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'users'
