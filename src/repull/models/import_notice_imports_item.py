from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_notice_imports_item_trigger import ImportNoticeImportsItemTrigger
from dateutil.parser import isoparse
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.import_notice_imports_item_stages_item import ImportNoticeImportsItemStagesItem





T = TypeVar("T", bound="ImportNoticeImportsItem")



@_attrs_define
class ImportNoticeImportsItem:
    """ 
        Attributes:
            import_id (UUID): The import's id on `GET /v1/connections/{id}/imports` and in the `account.import.*` webhooks.
            connection (str): The `{id}` of `GET /v1/connections/{id}/imports`: `{provider}:{accountId}`. Example:
                airbnb:477790856.
            provider (str):  Example: airbnb.
            channel (str): Display name of the channel or PMS. Example: Airbnb.
            account_id (str):  Example: 477790856.
            trigger (ImportNoticeImportsItemTrigger):
            started_at (datetime.datetime):
            last_activity_at (datetime.datetime):
            still_importing (list[str]): Stages not finished yet, e.g. `listings`, `reservations`, `conversations`,
                `reviews`, `payouts`. Example: ['reservations', 'conversations'].
            stages (list[ImportNoticeImportsItemStagesItem]):
            percent (int | None): Units done across all stages, 0–99. `null` while a stage does not know its size yet.
                Example: 52.
     """

    import_id: UUID
    connection: str
    provider: str
    channel: str
    account_id: str
    trigger: ImportNoticeImportsItemTrigger
    started_at: datetime.datetime
    last_activity_at: datetime.datetime
    still_importing: list[str]
    stages: list[ImportNoticeImportsItemStagesItem]
    percent: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice_imports_item_stages_item import ImportNoticeImportsItemStagesItem
        import_id = str(self.import_id)

        connection = self.connection

        provider = self.provider

        channel = self.channel

        account_id = self.account_id

        trigger = self.trigger.value

        started_at = self.started_at.isoformat()

        last_activity_at = self.last_activity_at.isoformat()

        still_importing = self.still_importing



        stages = []
        for stages_item_data in self.stages:
            stages_item = stages_item_data.to_dict()
            stages.append(stages_item)



        percent: int | None
        percent = self.percent


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "importId": import_id,
            "connection": connection,
            "provider": provider,
            "channel": channel,
            "accountId": account_id,
            "trigger": trigger,
            "startedAt": started_at,
            "lastActivityAt": last_activity_at,
            "stillImporting": still_importing,
            "stages": stages,
            "percent": percent,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice_imports_item_stages_item import ImportNoticeImportsItemStagesItem
        d = dict(src_dict)
        import_id = UUID(d.pop("importId"))




        connection = d.pop("connection")

        provider = d.pop("provider")

        channel = d.pop("channel")

        account_id = d.pop("accountId")

        trigger = ImportNoticeImportsItemTrigger(d.pop("trigger"))




        started_at = isoparse(d.pop("startedAt"))




        last_activity_at = isoparse(d.pop("lastActivityAt"))




        still_importing = cast(list[str], d.pop("stillImporting"))


        stages = []
        _stages = d.pop("stages")
        for stages_item_data in (_stages):
            stages_item = ImportNoticeImportsItemStagesItem.from_dict(stages_item_data)



            stages.append(stages_item)


        def _parse_percent(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        percent = _parse_percent(d.pop("percent"))


        import_notice_imports_item = cls(
            import_id=import_id,
            connection=connection,
            provider=provider,
            channel=channel,
            account_id=account_id,
            trigger=trigger,
            started_at=started_at,
            last_activity_at=last_activity_at,
            still_importing=still_importing,
            stages=stages,
            percent=percent,
        )


        import_notice_imports_item.additional_properties = d
        return import_notice_imports_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
